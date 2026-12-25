# V0 · Perspective-normalized visual board study

![Rectified reference](generated/rectified-source.png)

![Reconstructed normalized visual profile](generated/normalized-profile.svg)

The source at 35.75 s has the clearest unobstructed blue board boundary. This study maps four visible motor-eye centers from the perspective image to a **dimensionless square hypothesis**, then transforms 74 manually identified boundary landmarks and visually estimated ring outlines. The fit is exact at the four input correspondences by construction, not proof of physical accuracy. The opposed side-tab bounds remain dashed unresolved regions: they are not measured cutouts.

| Artifact | Meaning |
|---|---|
| [Exact source frame](../reference/frames/frame-15-035.75s.png) | Full-resolution CGI frame |
| [Landmarks](evidence/landmarks.json) | Image-pixel observations and assumptions |
| [Annotated source](generated/source-landmarks.png) | Original frame with review markers |
| [Rectified source](generated/rectified-source.png) | Perspective-adjusted view; not orthographic metrology |
| [Normalized profile](generated/normalized-profile.json) | Dimensionless coordinate data |
| [SVG profile](generated/normalized-profile.svg) | Reconstructed outline and eye graphics |
| [KiCad drawing](generated/visual-profile-NOT-FABRICATION.kicad_pcb) | Graphical `Dwgs.User` layer only; arbitrary workspace scale |
| [Native KiCad SVG preview](generated/kicad-visual-preview.svg) | Actual KiCad 10.0.9 exported drawing |

**Not a fabrication file:** no Edge.Cuts geometry, copper, pads, vias, real footprints, netlist, validated board thickness or physical motor dimensions. No ERC/DRC or flight approval is claimed; a graphics export is not electrical validation. The apparent eye holes and side strips are evidence, not mechanical interfaces.

Rebuild with Python + NumPy and Pillow using the [source script](../scripts/reconstruct_visual_profile.py). Original LED project sources are unchanged. See [engineering evidence and reusable tooling](../engineering/README.md).
