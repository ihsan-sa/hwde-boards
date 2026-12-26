# PCB-0003-B pd-trigger

USB-C PD trigger, 5 A / 100 W bench board, 48 x 30 mm, 2 layers, 2 oz copper. Same circuit, parts and
placement as [PCB-0003-A](../PCB-0003-A_pd-trigger), which was ordered. B changes the copper so it meets
JLCPCB's spacing limits for 2 oz boards.

**Not released for ordering yet.** See "Still open".

## What changed from A

| What | A | B |
|---|---|---|
| Spacing between copper | from 0.1525 mm | at least 0.16 mm, JLC's 2 oz limit |
| Thin signal tracks | 0.20 mm | 0.18 mm |
| J1's four wide end pads | 1.15 mm long, 0.18 mm from the peg holes | 1.07 mm long, at least 0.25 mm away |
| Copper pours | filled to 0.1524 mm | refilled to 0.16 mm |
| Back silkscreen | no board number | PCB-0003 REV B |

GND tracks and the 5 A VBUS tracks keep their widths.

## Checks, 2026-12-26

| Check | A | B |
|---|---|---|
| Schematic rules (erc) | 0 | 0 |
| Routed board (drc_routed) | 4 failures | 0 |
| JLC manufacturing (dfm) | 49 failures | 0 |
| Placement (place) | not run | 0 failures, 1 warning |
| Full verification (verify) | 38 failures | the same 38 |

## Still open

The 38 verify findings are in both revisions. The checks that find them were added after A was released.

- 28 footprints have an outline smaller than their pads.
- 4 vias sit under solder paste, three on U1's thermal pad and one on D1's.
- The two USB-C CC lines have no ESD protection.
- F1 is a 1 A fuse. The check compares it with 5 A because it touches VBUS. It only feeds the AUX header.
- SW1's footprint is marked through-hole but its pads are surface-mount.
- Two short `/VIND` track pieces are off the 45-degree grid.

There is no gerber zip until these are fixed or waived with a reason.

A's order files, routing work, logs and design document stay in A's folder. Older notes here that point to
`log/`, `routing/` or `reports/` mean A's copies.
