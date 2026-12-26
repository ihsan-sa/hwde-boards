# Via process for PCB-0022-A_lumina-node

- Vias with filling/capping requested: 0
- Vias inside SMD pads (via-in-pad): 33

Order option: select **via fill / plugged vias (epoxy filled, capped)** on the quote page. Standard tented vias drain paste from these joints.

| Ref | Pad | x (mm) | y (mm) | Filled in board |
|---|---|---|---|---|
| TP4 | 1 | 15.75 | 64.0 | NO |
| Q1 | 8 | 33.3 | 27.5 | NO |
| Q1 | 8 | 34.5 | 27.5 | NO |
| Q1 | 8 | 33.3 | 26.0 | NO |
| Q1 | 8 | 33.3 | 24.5 | NO |
| Q1 | 8 | 34.5 | 24.5 | NO |
| Q1 | 8 | 34.5 | 26.0 | NO |
| Q1 | 8 | 32.1 | 26.0 | NO |
| Q1 | 8 | 32.1 | 24.5 | NO |
| Q1 | 8 | 32.1 | 27.5 | NO |
| U4 | 4 | 64.6 | 25.2 | NO |
| U4 | 4 | 65.8 | 24.1 | NO |
| U4 | 4 | 65.8 | 22.9 | NO |
| U4 | 4 | 64.6 | 22.9 | NO |
| U4 | 4 | 64.6 | 24.1 | NO |
| U4 | 4 | 65.8 | 25.2 | NO |
| U4 | 2 | 69.85 | 24.0 | NO |
| JP2 | 2 | 87.95 | 59.6 | NO |
| JP2 | 2 | 88.8 | 59.6 | NO |
| JP2 | 2 | 88.8 | 60.45 | NO |
| JP2 | 2 | 87.95 | 60.45 | NO |
| JP2 | 2 | 87.95 | 58.75 | NO |
| JP2 | 2 | 88.8 | 58.75 | NO |
| JP2 | 2 | 87.95 | 61.3 | NO |
| JP2 | 2 | 88.8 | 61.3 | NO |
| JP1 | 2 | 69.2 | 58.15 | NO |
| JP1 | 2 | 67.5 | 59.0 | NO |
| JP1 | 2 | 68.35 | 59.0 | NO |
| JP1 | 2 | 68.35 | 58.15 | NO |
| JP1 | 2 | 66.65 | 59.0 | NO |
| JP1 | 2 | 66.65 | 58.15 | NO |
| JP1 | 2 | 67.5 | 58.15 | NO |
| JP1 | 2 | 69.2 | 59.0 | NO |

## Review addendum (independent review, 2026-12-09)

Added by hand after fab_export; fab_export rewrites this file, so re-append after any re-export.

| Ref | Pad | Net | Via in pad now? | Nearest via | Note |
|---|---|---|---|---|---|
| C1 | 1 | VIN | no | VIN vias 0.975 mm centre-to-pad-edge (ring about 0.68 mm clear) | Listed by review DFM-3 (first spin). No fill needed; covered by the order-wide fill anyway. |
| C5 | 2 | GND | no | GND via at (45.253, 28.072), centre 0.325 mm from the pad edge (ring about 0.03 mm clear) | Listed by review DFM-3. Fill and cap this via too, so it cannot wick paste from the pad edge. |

### Order step: confirm the via option first

1. In the JLC cart, confirm that a 2-layer board can select **Epoxy Filled & Capped** via covering. If it can, select it and continue.
2. If it cannot (review finding 2 fallback), stop before paying:
   - move the Q1 drain-pad vias (9 x 0.3 mm) and the U4 tab vias (6) to the pad edge behind a solder-mask dam, or tent them from B.Cu;
   - re-run the dfm gate and fab_export, then order with tented vias.
   - JP1, JP2 and TP4 carry no paste and can stay tented.
