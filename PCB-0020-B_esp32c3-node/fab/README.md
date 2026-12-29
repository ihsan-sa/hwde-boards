# PCB-0020-B esp32c3-node: order notes

These files were made on 2026-12-29 from `kicad/PCB-0020-B_esp32c3-node.kicad_pcb`. `reports/fab_export.json` has the
checksum of every Gerber here, and `panel/fab_export.json` has the ones in `panel/`.

## Send the files in `panel/`

JLC sells U1 (the Wi-Fi module) and U5 (the BME280 sensor) for Standard assembly only. Standard needs at least 70 x 70 mm
with rails, and this board is 36.8 x 44 mm. So `panel/` holds one board in a 70 x 70 mm frame. The files beside this page
are the same board without the frame, for an order of bare boards.

## What to pick on JLC's order page

| Field | Value |
|---|---|
| Gerbers | `panel/PCB-0020-B_esp32c3-node-panel_gerbers.zip` |
| Layers | 2 |
| Dimensions | 70 x 70 mm |
| PCB Qty | 5. JLC counts panels, and each has one board |
| Different Design | 1 |
| Delivery Format | Panel by Customer |
| Thickness | 1.6 mm |
| Copper | 1 oz |
| Solder mask | green |
| Surface Finish | ENIG. J1's contacts are 0.5 mm apart and U5's pads are small, and HASL can bridge them or leave them uneven |
| Via filling | not needed. No via sits in a soldered pad |
| Assembly | Standard, top side only, 61 parts a board, with `panel/BOM.csv` and `panel/CPL.csv` |
| Confirm Parts Placement | yes |
| Panel removal | no. Cut the boards out yourself, see below |

JLC listed all 32 kinds of part on 2026-12-29 and had enough of each for five boards. Our estimate for five is about
USD 215 before shipping: 94 for parts, 118 for assembly and 2 for the bare panels. ENIG costs extra, and we have no price
for it. JLC's price for bare boards has been two to three times our table's.

## Remarks to paste into the order

In PCB Remark:

> This is our own panel, one board in a 70 x 70 mm frame held by four tabs. Please make it as drawn. Do not add rails and
> do not panelise it again.

In the assembly's remark:

> U1's antenna stands 5.4 mm past the top edge of the board, over the open pocket in the frame. This is on purpose. Please
> tell us before you start if your machines can't place it.
>
> U5 is a Bosch BME280 humidity sensor with an open hole in its lid. Use no-clean solder paste. Do not wash the board or
> clean it with alcohol. Keep flux, liquids and compressed air off U5. Reflow it 3 times at most, and never in vapour phase.
>
> Please deliver the boards in their frames.

## Check in JLC's picture of the assembled board

The angles are in `panel/CPL.csv`. We compared the pads and pin names of all 61 parts with JLC's own drawing of each one,
and they match. A part that JLC's picture shows turned the other way will fail, so look at each one before you pay. Left,
right, top and bottom are with the USB socket at the bottom.

| Part | What it is | Angle | What you should see |
|---|---|---|---|
| U1 | ESP32-C3-MINI-1 | 0 | the antenna over the top edge, and pin 1 at the top left. The small hole in its lid, at the bottom left, isn't pin 1 |
| U2 | MCP73831 charger | 90 | pin 1 at the bottom right |
| U3 | RT9080-33 | 0 | pin 1 at the bottom left |
| U4 | USBLC6-2SC6 | 180 | pin 1 at the top right |
| U5 | BME280 | 180 | pin 1 at the bottom left |
| U6 | TPS25200 | 270 | pin 1 at the top right |
| U7 | LM66200 | 270 | pin 1 at the top left |
| U8 | LM66100 | 180 | pin 1 at the top right |
| D1 | SMF6.0A clamp | 90 | the bar (cathode) at the bottom |
| D2 | red LED, charging | 180 | + (anode) on the left |
| D10 | green LED | 180 | + (anode) on the left |
| D4 | PESD5V0U2BT | 270 | the single leg at the top |
| D11, D12, D13, D14 | PESD5V0U2BT | 180 | the single leg on the right |
| Q2 | AO3400A | 90 | the single leg at the bottom |
| Q3 | AO3400A | 0 | the single leg on the left |
| J1 | USB-C socket | 0 | the opening at the bottom edge |
| J2 | battery socket | 0 | the opening at the bottom edge, + on the left |
| J3 | Qwiic socket | 270 | the opening at the left edge |

## Cutting the boards out

Four tabs hold each board: two at the top and one on each side. Cut them with side cutters. Don't snap them, because that
bends the board and can crack the ceramic capacitors. J4's and J5's pads start 1.0 and 1.4 mm from a tab. Keep dust off
U5 and don't blow the board clean.

Then leave the boards in a room at about 25 °C and over 40% humidity for more than five days. Don't bake them. Until
then U5's humidity reading can be off from the heat of soldering (Bosch's HS006 guide, 3.3).

## Headers you can add by hand

J4 and J5 come empty. Their holes are 1.1 mm wide and 2.54 mm apart, so ordinary pin rows fit. The pin names are printed
on the back, and the table is in [the README](../README.md#pins). Don't wash the board after you solder them.
