# Library edits - boards/pd-trigger/lib/aiee.pretty

Hand edits to pulled easyeda2kicad footprints. Every edit here was made by the P3
librarian agent under explicit orchestrator approval. Re-pulling a part with
`lib_pull.py --overwrite` DISCARDS these edits - re-apply from this file if that happens.
(Do not re-pull just to "clean up": the EasyEDA CAD endpoint rate-limits after ~3 passes,
and symbol pulls are not idempotent for names containing a space or `/`.)

Untouched by every edit below: all SMD pad geometry (position, size, shape, layers), all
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
