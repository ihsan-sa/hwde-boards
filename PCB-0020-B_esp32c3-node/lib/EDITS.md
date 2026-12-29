# Library edits

What revision B's library changes from revision A's. All sizes are in mm, x by y.

## Parts added and removed

Copied from PCB-0015-B: SMF6.0A (C2857264, D1), PESD5V0U2BT (C2905622, D4 and D11-D14), LM66100DCKR (C2869734, U8),
0603WAF1000T5E (C22775, R8). The footprints for the 0603 and 0805 capacitors, 0603 resistors, both LEDs, the
buttons, J1 and J3 are PCB-0015-B's too.

Pulled from LCSC: TPS25200DRVR (C128401, U6), LM66200DRLR (C3235556, U7), AO3400A (C20917, Q2 and Q3),
1206W4F100LT5E (C25334, R23 and R24), 0805W8F100KT5E (C25271, R26), 0603WAF2201T5E (C4190), 0603WAF1203T5E
(C25808, R21), 0603WAF4702T5E (C25819, R25).

Removed, since no part uses them now: the symbols `SMF5.0A_C284108`, `AO3401A`, `B5819W_C8598` and `0603WAF1003T5E`,
and both SOD-123 footprints.

## Pads set to the maker's drawing

| Footprint | On | Pads now | Drawing |
|---|---|---|---|
| SOT-23-5_L3.0-W1.7-P0.95-LS2.8-BL | U2 | 0.60 x 1.10 at y +-1.40 | Microchip C04-2091A, DS20001984G page 23 |
| SOT-23-6_L2.9-W1.6-P0.95-LS2.8-BL | U4 | 0.60 x 1.20 at y +-1.15 | ST DS4260 rev 7, figure 19 |
| LGA-8_BME280_BL | U5 | 0.50 x 0.35 at x +-1.025, 0.65 apart | Bosch BST-BME280-DS001-23, figure 21 |
| WSON-6_L2.0-W2.0-P0.65-TL-EP | U6 | 0.45 x 0.30 at x +-0.975, 0.65 apart; pad 7 1.00 x 1.60 with two 1.00 x 0.70 paste windows | TI DRV0006A |
| SOT-583-8_L2.1-W1.2-P0.50-LS1.6-BL | U7 | 0.30 x 0.67 at y +-0.74, 0.50 apart | TI DRL0008A |

TI draws two 0.2 mm vias in U6's pad 7. There are none here, since open vias under paste drain the solder.

## Outlines, dots and print

- Outlines (`F.CrtYd`) now go round the pads on U1-U7, J2 and SOT-23-3 (Q2, Q3).
- The pin 1 dot sits outside the part on U1, U2, U4, U5, U6, U7 and J2, so it shows once the part is fitted.
- Every silk line on U1-U7, J2, J4, J5, Q2, Q3, R23, R24 and R26 is at least 0.15 wide and 0.15 from the pads, except
  U7's two, which are 0.14 from them.
- D2 (`LED-SMD_L1.6-W0.8-R-RD`): its lines are 0.15 wide at y +-0.625. They were 0.25 wide at +-0.70 and touched R4's
  print.
- U4's dot is at (-0.95, 2.25), 0.4 across, above pin 1. U1's is at (-6.77, -4.00), 0.31 across, and U1's left line now
  starts at y -3.40 to leave room for it.
- J4 and J5: holes 1.10, were 1.00. A header's square pin is 0.90 across its corners.
- U1: the nine ground pads under the module have 1.20 paste windows (0.95 on the one with the cut corner), so vias can
  go between them. Copper and mask are unchanged.

## Pin types

TPS25200DRVR: pin 1 `power_out`, pin 6 `power_in`. LM66200DRLR: pin 2 `power_out`, pins 3 and 6 `power_in`. LCSC marks
nearly every pin passive, and then ERC can't see what drives `+5V` or `VSYS`.

## 3D models

The body clash check needs a model to judge a part. These lines only place the models. No pad or line moved.

- J1 (USB-C): `aiee.3dshapes/USB_C_Receptacle_HRO_TYPE-C-31-M-12.step`, copied unchanged from KiCad's demo project
  `royalblue54L_feather` (licence CERN-OHL-P v2). KiCad's stock library has no model for this part. Offset Y -1.4: our
  footprint's origin sits 1.4 from the one the model was drawn for.
- J2 (battery socket): `aiee.3dshapes/JST_S2B-PH-SM4-TB.step`, drawn by `aiee.3dshapes/JST_S2B-PH-SM4-TB.py` from JST's
  drawing: the body, two pins and two solder tabs. The cavity's depth and the slope at the back are drawn by eye.
- J3 (Qwiic): KiCad's stock `JST_SH_SM04B-SRSS-TB_1x04-1MP_P1.00mm_Horizontal.step`, offset Y -0.06.
- J4 and J5: KiCad's stock pin headers. They show what you would solder in. The board comes without them.

LCSC's own `(model ...)` lines are left out on every pulled part.
