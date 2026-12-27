# Library edits - boards/pd-trigger/lib/aiee.pretty

Hand edits to pulled easyeda2kicad footprints. The July edits were made by the P3
librarian agent under explicit orchestrator approval. Revision B's are at the end. Re-pulling a part with
`lib_pull.py --overwrite` DISCARDS these edits - re-apply from this file if that happens.
(Do not re-pull just to "clean up": the EasyEDA CAD endpoint rate-limits after ~3 passes,
and symbol pulls are not idempotent for names containing a space or `/`.)

Untouched by the July edits: all SMD pad geometry (position, size, shape, layers), all
courtyard geometry, all 3D model references, all `(property "LCSC Part" ...)` values.
Only `F.SilkS` graphics, two mechanical hole padstacks, and the `(model ...)` path string
changed.

## 2026-07-28 - P3 librarian

### Edit 0 (housekeeping, all 16 footprints): absolute 3D model paths

`lib_pull.py` was invoked with a RELATIVE `--out-dir`, and easyeda2kicad copies that
string verbatim into every footprint:

- BEFORE: `(model "boards/pd-trigger/lib/aiee.3dshapes/<name>.wrl"`
- AFTER:  `(this list was already cut off here in revision A)

## 2026-12-26 - revision B

### USB-C-SMD_MC-311D: the four wide end pads are 0.08 mm shorter on the peg side

Pads A1-B12, B1-A12, A4-B9, B4-A9.

- BEFORE: 0.600 x 1.150 mm, centre y = -2.38
- AFTER:  0.600 x 1.070 mm, centre y = -2.42

The outer end of each pad stays where it was. The gap from pad to locating-peg hole goes from 0.18 mm
to 0.25 mm or more. JLC asks for 0.20 mm and the project rule for 0.25 mm. Paste and mask follow the pad.
The same edit is on J1 in the board file.

### 14 footprints: the outline now goes round the pads

The F.CrtYd rectangles that came with the parts were body size, so pads stuck out of them. Each one is now
at least 0.25 mm clear of every pad, and goes round the whole body. `CONN-TH_P5.08_KF128-5.08-2P` and
`HDR-TH_2P-P2.54-V-M-3` were already big enough and are as they were.

| Footprint | On | Outline before (mm) | Outline after (mm) |
|---|---|---|---|
| C0603 | C2, C5 | 1.60 x 0.80 | 2.70 x 1.40 |
| C1206 | C1A, C1B | 3.20 x 1.60 | 5.20 x 2.30 |
| ESSOP-10_L4.9-W3.9-P1.0-LS6.0-TL-EP | U1 | 4.90 x 3.90 | 5.10 x 8.00 |
| F1206 | F1 | 3.20 x 1.60, one side missing | 4.60 x 2.30 |
| LED0603-RD | D5 | 1.60 x 0.80 | 2.80 x 1.30 |
| LED0603-RD_GREEN | D3, D6 | 1.60 x 0.80 | 2.90 x 1.30 |
| R0603 | R1, R3-R9, R12, R14 | 1.60 x 0.80 | 2.90 x 1.40 |
| R0805 | R13 | 2.00 x 1.28 | 3.70 x 1.90 |
| R1206 | R2A, R2B, R10 | 3.10 x 1.58 | 4.70 x 2.30 |
| SOT-23-3_L2.9-W1.3-P1.90-LS2.4-BR | D2, D7 | 1.30 x 2.90 | 3.50 x 3.10 |
| SOT-363-6_L2.2-W1.3-P0.65-LS2.1-BL | Q1 | 2.15 x 1.25 | 2.20 x 3.00 |
| SW-SMD_6P-L7.6-W6.0-P2.54-LS9.3-BL | SW1 | 7.62 x 6.00 | 7.70 x 10.90 |
| USB-C-SMD_MC-311D | J1 | 8.94 x 7.35 | 10.20 x 8.35 |
| WSON-6_L2.0-W2.0-P0.65-BL-EP | D1 | 2.00 x 2.00 | 2.20 x 3.00 |

No part moved on the board, and no two of the new outlines overlap.

### ESSOP-10 and WSON-6: solder paste in windows, clear of the vias

- U1's pad 11 (3.30 x 2.10 mm). BEFORE: one opening over the whole pad. AFTER: six openings of 0.90 x 0.70 mm,
  55 % of the pad, 0.125 mm or more from the three via holes.
- D1's pad 7 (1.60 x 1.00 mm). BEFORE: one opening over the whole pad. AFTER: two openings of 0.50 x 0.90 mm,
  56 % of the pad, 0.10 mm from the via hole.

The openings are pads with no number, on F.Paste only. Copper and solder mask are as they were.

### SW1: marked surface-mount

`SW-SMD_6P-L7.6-W6.0-P2.54-LS9.3-BL` said `(attr through_hole)`. All its pads are surface-mount, so it now
says `(attr smd)`.

### aiee.kicad_sym: PESD5V0S2BT added for D7

Pulled as C49338 on 2026-12-26. D7 uses the board's own `SOT-23-3_L2.9-W1.3-P1.90-LS2.4-BR`, the same footprint
as D2. Pins, from Nexperia's datasheet of 23 August 2018, table 2: 1 = K1, 2 = K2, 3 = K, the side the two
diodes share.
