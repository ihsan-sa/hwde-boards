# Via fill request: PCB-0023-A lumina-par2 (P9c review M-1; P9e recheck r-1/r-3)

Fab process wanted: **POFV, epoxy filled and capped (IPC-4761 Type VII) on ALL
vias, board-wide.** The gerber job file has no via-fill field, so this must be
selected on the fab's quote page (JLC: "Via Covering: Epoxy Filled & Capped",
a board-wide option). Do not fill per list: the lists below name the vias where
the fill matters most (in or touching an SMD pad), not the only vias to fill.

Ordering POFV (about USD 17 extra) is the owner's call. This note only makes
sure the request is not lost at order time.

## Vias with centre in a pad (37: 30 from fab_export.via_fill_facts at P9c, 4 at P9g, 1 at P9h, 2 at P9i)

- U11-U14 exposed pad (pad 11), 0.45/0.2 vias, 4 per part:
  - U11: (66.3, 54.85) (67.7, 54.85) (66.3, 56.15) (67.7, 56.15)
  - U12: (51.3, 54.85) (52.7, 54.85) (51.3, 56.15) (52.7, 56.15)
  - U13: (36.3, 54.85) (37.7, 54.85) (36.3, 56.15) (37.7, 56.15)
  - U14: (21.3, 54.85) (22.7, 54.85) (21.3, 56.15) (22.7, 56.15)
- DFM-1, +5V 0.45/0.2 vias in 0603/0805 pads:
  R1.1 (12.75, 24.45), R5.1 (23.4, 24.3), R64.1 (51.9, 75.65),
  R110.1 (69.2, 53.15), R130.1 (54.2, 53.15), R150.1 (39.6, 53.75),
  R170.1 (24.35, 52.6), C60.1 (53.4, 68.95), C7.1 (22.25, 32.45)
- DFM-2, power vias in capacitor pads:
  C1.1 (62.834, 15.724), C100.1 (67.117, 37.138),
  C120.1 (37.138, 37.138), C131.2 (23.67, 49.04)
- Q11 pad 3 via (SW1): (61.1, 43.1)
- D2 pad 2 (GND, input crowbar return), 0.6/0.3 vias, added at P9g/P9h (reviews
  p9f-recheck M-1, p9g-recheck m-1): (51.8, 20.8) (53.2, 20.8) (51.8, 21.9)
  (53.2, 21.9) (52.5, 21.35)
- C130 and C100 pad 2 (GND, buck input cap return), 0.6/0.3 vias, 3rd via
  added at P9i: C130.2 (22.8, 39.4), C100.2 (67.8, 39.4)

## Vias whose hole breaks into a pad (9; centre outside the pad, P9e r-3)

0.3 mm drill unless noted; the drill overlaps SMD pad copper, so for wicking
these are in-pad vias:
C110.1 (54.269, 37.138), R102.1 (62.834, 37.138), R120.1 (41.421, 37.138),
R123.1 (49.986, 37.138), R142.1 (32.855, 37.138), R160.1 (11.441, 37.138),
R163.1 (20.007, 37.138) (all VIN), D7.2 (39.827, 30.076) GND,
TP2.1 (26.3, 24.3) +5V (0.2 mm drill).

## Vias whose hole is tangent to a pad edge (P9e r-1)

Hole edge 0.000-0.001 mm from pad copper (0.062 mm for the C100 second via);
with pad-to-mask clearance 0 the tent has no mask dam here:
- C1x0 GND (pad 2): C100 (67.8, 40.638) and (68.75, 40.7), C110 (52.8, 40.638),
  C120 (37.8, 40.638), C130 (22.8, 40.638) and (23.75, 40.638)
- D11-D14 anode GND (pad 2): (66.5, 43.625) (51.5, 43.625) (36.5, 43.625)
  (21.5, 43.625)
- D2 GND (pad 2) top edge, 0.6/0.3 (hole edge on the pad edge, by geometry):
  (51.4, 19.95) and (53.6, 19.95) added at P9g, and (52.5, 19.95) from before
- U11-U14 pad 11 edge vias 0.6/0.3: (68.095, 55.5) (53.095, 55.5)
  (38.095, 55.5) (23.095, 55.5)
- Others of the same kind (GND): C1.2, C2.2, C3.2, C4.2, C5.2, C7.2, C121.2,
  D3.2, D6.2, TP9.1, U1.2, U2.2, U4.2, U5.2

Vias were not moved (P9e). Lists from a hole/annulus-vs-pad scan of the board
at P9e (script $TMPDIR/a5977_p9e_inpad.py, copied from the P9c recheck).

Coordinates are board mm (KiCad, origin top left, y down).

If POFV is not ordered, every via listed above will wick solder at reflow;
inspect U11-U14 pad 11, Q11 pad 3, D2 pad 2 (5 open vias in the pad plus 3
on its top edge, SMB part) and the C1x0/D1x GND joints (X-ray or
cross-section on one board).

Note: pcb-flow fab_export rewrites fab/VIA-FILL.md on export. After any
export, check that the fill request and this via list are still there.
