# Engineering and evidence register

## Source observations

| Source time | Observed CGI or caption claim | Qualification |
|---|---|---|
| 2.40 s | Exploded assembly with four cylindrical motors, two propeller colors, board and battery below | Visual only |
| 3.75 s | Bare top: blue surface, gold-colored visual features, white markings; side eyes cropped | No package, copper layer or net assignments inferred |
| 9.00 s | Flat slab edge and opposed pairs of rounded strips | Thickness and strip attachment unknown |
| 19.10–19.50 s | Four propellers, diagonally paired orange/white colors, central board | Color is observed; geometry not dimensional |
| 29.00–29.75 s | Underside battery region before/after illustration of placement | Battery envelope and retention not identified |
| 35.75 s | Complete bare top outline with four rounded eye regions | Best outline tracing view |
| 36.30 s | Yellow outline highlight | Visual confirmation only; glow masks exact edge |

Captions name ESP32, MPU6050, four 720 motors, 55 mm propellers, four MOSFETs, single-cell LiPo, 3.3 V regulator, TP4056 charger, and ESP-Drone firmware. These are creator claims, not a verified BOM, part numbers, actual scale, electrical schematic or flight evidence. Parts list and narration are retained in the private reference package. Exact physical reproduction requires source CAD or real measured hardware and component documentation. No functional flight controller, wiring, firmware modifications, fabrication, assembly or flight testing has been performed.

## Tooling adapted from the LED lattice

| Verified source | Reused method, not shared product design |
|---|---|
| [LED Lattice Digital Twin reproduction procedure](https://github.com/EMBLEM-NLP/led-lattice-digital-twin/blob/3884f5665d6199b96f9749a265133fd09c687745/REPRODUCE.md) | Immutable source frames and hashes; observed vs hypothesized geometry |
| [Electronics Toolkit: draft PR #1 — Add verified local KiCad safe review pilot](https://github.com/EMBLEM-NLP/electronics-toolkit/pull/1) | Native CLI version, isolated review exports, source integrity; the remote bridge remains registered-fixture only |
| [Electronics Toolkit: draft PR #2 — Add verified compact 6 × 8 mm three-LED end-to-end review](https://github.com/EMBLEM-NLP/electronics-toolkit/pull/2) | Source-pinned native geometry and visual artifact verification patterns; no LED circuit reused |
| [Volumetric LED Matrix: draft PR #2 — Add checked KiCad node, eight-node lattice pilot and shared SDK](https://github.com/EMBLEM-NLP/volumetric-led-matrix/pull/2) | Shared SDK/CLI/MCP manifest and evidence parity architecture; LED topology functions are not aircraft design functions |

The local official KiCad CLI v10.0.9 exported the current graphical sketch successfully (seven gr_poly elements on Dwgs.User). The remote Mac engineering bridge returned HTTP 429; no arbitrary new board was registered, and no source fixture was changed.

## Qualification gates

1. Preserve original source and frame hash.
2. Establish a measured calibration reference; the propeller nominal claim alone in uncalibrated CGI is insufficient.
3. Resolve separate/integral strips and exact board/eye geometry with source CAD or physical measurements.
4. Reconcile manufacturer-documented component identity and footprints independently; identify unresolved parts rather than assume a specific device.
5. Separate visual reconstruction from actual unarmed hobby-device engineering, electrical validation and any real-world testing. No manufacturing or flight claims until separately verified.

The current V0 is a useful nonfunctional visual model of the source, not a completed exact device.
