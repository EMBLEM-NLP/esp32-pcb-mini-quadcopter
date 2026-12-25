#!/usr/bin/env python3
"""Rebuild the normalized, NON-FABRICATION visual profile from one annotated CGI source frame."""
from pathlib import Path
import json, math, hashlib, uuid
import numpy as np
from PIL import Image, ImageDraw

BASE=Path(__file__).resolve().parents[1]
E=BASE/"geometry"/"evidence"
OUT=BASE/"geometry"/"generated"
OUT.mkdir(exist_ok=True,parents=True)
cfg=json.loads((E/"landmarks.json").read_text())
src=BASE/cfg["source_frame"]
photo=Image.open(src).convert("RGB")
assert list(photo.size)==cfg["image_dimensions"]
labels=["top","right","bottom","left"]
camera=np.array([cfg["motor_centers_px"][x] for x in labels],float)
unit=np.array([[0,-1],[1,0],[0,1],[-1,0]],float)
# Planar projective fit with four assumed square eye centers; calibration is not physical.
def homography(a,b):
    rows=[]; vals=[]
    for (x,y),(u,v) in zip(a,b):
        rows.extend([[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]])
        vals.extend([u,v])
    return np.append(np.linalg.solve(np.array(rows),np.array(vals)),1).reshape(3,3)
H=homography(camera,unit)
def map_pts(points):
    p=np.column_stack((np.array(points,float),np.ones(len(points))))
    q=p@H.T
    return q[:,:2]/q[:,2,None]
outline=map_pts(cfg["outer_contour_px"])
rings=[]
for name in labels:
    cx,cy=cfg["motor_centers_px"][name];rx,ry=cfg["ring_eye_radii_px"][name]
    pixels=[(cx+rx*math.cos(t),cy+ry*math.sin(t)) for t in np.linspace(0,2*math.pi,49,endpoint=False)]
    rings.append(map_pts(pixels))
boxes=[]
for x0,y0,x1,y1 in cfg["unresolved_tab_bounds_px"]:
    boxes.append(map_pts([(x0,y0),(x1,y0),(x1,y1),(x0,y1)]))
def poly_path(p):
    return "M "+" L ".join(f"{x:.4f},{y:.4f}" for x,y in p)+" Z"
allpts=np.concatenate([outline,*rings,*boxes])
assert np.isfinite(allpts).all()
def desc(p):
    return [[round(float(x),6),round(float(y),6)] for x,y in p]
geo={"source_sha256":hashlib.sha256(src.read_bytes()).hexdigest(),"source_timestamp_s":cfg["timestamp_s"],"coordinate_system":"dimensionless; fitted motor-eye center radius=1; perspective square hypothesis only","fit_motor_centers":desc(map_pts(camera)),"outline":desc(outline),"eye_graphics": [desc(x) for x in rings],"unresolved_tab_bounds":[desc(x) for x in boxes],"manufacturing_authorized":False}
(OUT/"normalized-profile.json").write_text(json.dumps(geo,indent=2)+"\n")
path=poly_path(outline)+" "+" ".join(poly_path(x) for x in rings)
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="-1.48 -1.48 2.96 2.96">
<rect x="-1.48" y="-1.48" width="2.96" height="2.96" fill="#f5f7fa"/>
<g stroke="#dbe2ea" stroke-width=".003"><path d="M -1.45,0 H 1.45 M 0,-1.35 V 1.35"/></g>
<g fill="none" stroke="#7191ad" stroke-width=".005" stroke-dasharray=".02,.02">{"".join(f'<path d="{poly_path(b)}"/>' for b in boxes)}</g>
<path d="{path}" fill="#1b4e91" fill-rule="evenodd" stroke="#b79a42" stroke-width=".011" stroke-linejoin="round"/>
<g fill="none" stroke="#def3ff" stroke-width=".006">{"".join(f'<path d="{poly_path(x)}"/>' for x in rings)}</g>
<g fill="#14243a" font-family="sans-serif" font-size=".056"><text x="-1.38" y="-1.35">NORMALIZED VISUAL PROFILE · 35.75 s</text><text x="-1.38" y="1.42">Dimensionless · dashed regions unresolved · NOT FABRICATION</text></g>
</svg>'''
(OUT/"normalized-profile.svg").write_text(svg)
# Overlay manual annotation on the exact source frame.
im=photo.copy();d=ImageDraw.Draw(im)
p=[tuple(v) for v in cfg["outer_contour_px"]];d.line(p+[p[0]],fill=(0,255,220),width=4)
for name,(x,y) in cfg["motor_centers_px"].items():
    d.ellipse((x-7,y-7,x+7,y+7),outline=(255,230,0),width=4);d.text((x+12,y-20),name,fill=(255,230,0))
for b in cfg["unresolved_tab_bounds_px"]:d.rectangle(tuple(b),outline=(255,180,0),width=3)
im.save(OUT/"source-landmarks.png")
# Warp using inverse homography; this is a perspective-normalized source image, not CAD.
size=1000; lo=-1.38; span=2.76
pixel_to_unit=np.array([[span/size,0,lo],[0,span/size,lo],[0,0,1]])
inverse=np.linalg.inv(H)@pixel_to_unit;inverse/=inverse[2,2]
rect=photo.transform((size,size),Image.Transform.PERSPECTIVE,tuple(inverse.flatten()[:8]),Image.Resampling.BICUBIC)
rect.save(OUT/"rectified-source.png")
# Native KiCad graphical sketch: arbitrary display mapping on Dwgs.User only, no Edge.Cuts, nets, drills or parts.
def coords(p): return f"{100+20*p[0]:.4f} {100+20*p[1]:.4f}"
def kd(p,label):
    pts=" ".join(f"(xy {coords(v)})" for v in p)
    ident=uuid.uuid5(uuid.NAMESPACE_URL,"visual-study/"+label)
    return f'(gr_poly (pts {pts}) (stroke (width 0.20) (type default)) (fill none) (layer "Dwgs.User") (uuid "{ident}"))'
board='''(kicad_pcb (version 20241229) (generator "pcbnew")
  (general (thickness 1.6))
  (paper "A4")
  (layers (0 "F.Cu" signal) (31 "B.Cu" signal) (36 "B.SilkS" user "B.Silkscreen") (37 "F.SilkS" user "F.Silkscreen") (40 "Dwgs.User" user "User.Drawings") (44 "Edge.Cuts" user))
  (setup (pad_to_mask_clearance 0))
'''+"\n".join([kd(outline,"outline")]+[kd(v,"eye-"+str(i)) for i,v in enumerate(rings)]+[kd(v,"uncertain-box-"+str(i)) for i,v in enumerate(boxes)])+"\n)\n"
(OUT/"visual-profile-NOT-FABRICATION.kicad_pcb").write_text(board)
print(json.dumps({"source_sha256":geo["source_sha256"],"outline_points":len(outline),"ring_graphics":len(rings),"projective_fit_max_residual":float(np.max(np.linalg.norm(map_pts(camera)-unit,axis=1))),"functional_copper":False,"fabrication_outline":False}))
