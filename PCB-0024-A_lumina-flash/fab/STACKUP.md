# Stackup and layer order for PCB-0024-A_lumina-flash

Order as **JLC04162H-7628A**: 4 layers, 1.6 mm finished, outer 2 oz, inner 0.5 oz, lead-free HASL, green mask.

| # | Gerber layer | Copper | Dielectric below | Content |
|---|---|---|---|---|
| 1 | F.Cu (GTL) | 2 oz, 0.070 mm | prepreg 7628 x2, 0.428 mm | top: parts, power pours, signals |
| 2 | In1.Cu (G1) | 0.5 oz, 0.015 mm | core 0.55 mm | solid GND plane |
| 3 | In2.Cu (G2) | 0.5 oz, 0.015 mm | prepreg 7628 x2, 0.428 mm | BANK region, V+ corner, /charger/SW island, signals |
| 4 | B.Cu (GBL) | 2 oz, 0.070 mm | | bottom: GND pour, BANK spine, signals |

- Layer order top to bottom is F.Cu, In1.Cu, In2.Cu, B.Cu. In1 must be the GND plane next to the top layer; do not swap the inner layers.
- No impedance control is needed (no controlled-impedance nets).
- Via fill: see VIA-FILL.md (epoxy filled, capped).
