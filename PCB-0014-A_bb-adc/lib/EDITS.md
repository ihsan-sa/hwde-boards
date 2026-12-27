# Library edits, PCB-0014-A

Hand edits to the footprints in `lib/aiee.pretty`. `lib_pull.py --overwrite` undoes them, so make them again from this
list if a part is pulled again.

## 2026-12-27: the outline now goes round the pads

The F.CrtYd rectangles that came with the parts were body size, so pads stuck out of them. Each one is now at least
0.25 mm clear of every pad, and goes round the whole body. The other two footprints (J1's and J2's) were already big
enough.

| Footprint | On | Outline before (mm) | Outline after (mm) |
|---|---|---|---|
| C0402 | C2, C4, C6 | 1.00 x 0.50 | 1.90 x 1.10 |
| C0603 | C5, C7 | 1.60 x 0.80 | 2.70 x 1.40 |
| C0805 | C1, C8 | 2.00 x 1.24 | 4.00 x 1.90 |
| C1210 | C3 | 3.20 x 2.50 | 5.20 x 3.20 |
| R0603 | R6, R7, R8 | 1.60 x 0.80 | 2.90 x 1.40 |
| R0805 | R1 to R5 | 2.00 x 1.28 | 3.70 x 1.90 |
| SOIC-8_L5.0-W4.0-P1.27-LS6.0-BL | U2 | 5.00 x 4.00 | 5.00 x 7.90 |
| SOT-23-5_L3.0-W1.7-P0.95-LS2.8-BR | U3 | 1.60 x 2.90 | 4.20 x 3.00 |
| VSSOP-8_L3.0-W3.0-P0.65-LS5.0-BL | U1 | 3.00 x 3.00 | 3.00 x 6.50 |

C1 moved 2.5 mm left for this, so its outline clears J2's. No two of the new outlines overlap.
