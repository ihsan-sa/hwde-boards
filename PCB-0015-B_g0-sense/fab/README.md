# PCB-0015-B g0-sense: order notes

These files were made on 2026-12-29 from `kicad/PCB-0015-B_g0-sense.kicad_pcb`. `reports/fab_export.json` has the
checksum of every Gerber.

## What to pick on JLC's order page

| Field | Value |
|---|---|
| Gerbers | `PCB-0015-B_g0-sense_gerbers.zip` |
| Layers | 2 |
| Size | 52 x 40 mm |
| Thickness | 1.6 mm |
| Copper | 1 oz |
| Finish | HASL, as the brief asks. J1's contacts are 0.5 mm apart and HASL can bridge them. ENIG is flatter and costs more |
| Solder mask | green |
| Via filling | not needed. No via sits in a soldered pad |
| Assembly | Economic, top side only, 33 parts, with `BOM.csv` and `CPL.csv` |

JLC listed all 22 kinds of part for Economic assembly on 2026-12-28 and had enough of each for five boards.

## Remarks to paste into the order

> U3 is a Sensirion SHT40 humidity sensor. Use no-clean solder paste. Do not wash or clean the board after assembly.
> No vapour-phase reflow. No hand rework on U3.
>
> Please put no break-off tabs or mouse bites on the right-hand edge between the two slots, where U3 sits
> (x = 172 mm, y = 96.55 to 103.45 mm in the Gerbers).

That piece of edge is the end of the tongue that carries U3. A tab there would bend the tongue when it breaks off.

## Check in JLC's picture of the assembled board

The angles are in `CPL.csv`. We compared pin 1 of each of these parts with the part's own EasyEDA drawing and with the
schematic. A part that JLC's picture shows turned the other way will fail, so look at each one before you pay. Left,
right, top and bottom are as printed, with the USB socket on the left.

| Part | What it is | Angle | What you should see |
|---|---|---|---|
| C3 | 22 uF tantalum | 90 | + at the bottom |
| D1 | SMF6.0A clamp | 0 | the bar (cathode) on the left |
| D2 | red LED, power | 90 | + (anode) at the top |
| D10 | green LED | 90 | + (anode) at the top |
| D3 | PESD5V0U2BT | 180 | the single leg on the right |
| D11 | PESD5V0U2BT | 270 | the single leg at the top |
| D12, D13 | PESD5V0U2BT | 90 | the single leg at the bottom |
| U1 | AMS1117-3.3 | 90 | the wide tab at the bottom |
| U2 | STM32G030F6P6TR | 180 | pin 1 at the top right, by the dot |
| U3 | SHT40-AD1B-R3 | 90 | pin 1 at the bottom left, by the dot |
| U4 | LM66100DCKR | 270 | pin 1 at the top left, by the dot |
| J1 | USB-C socket | 270 | the opening at the left edge |
| J2 | Qwiic socket | 0 | the opening at the bottom edge |

## Headers you can add by hand

J3 and J4 come empty. They take a Molex KK 254 header, 22-27-2041 (LCSC C504991). Don't wash the board after you
solder them.

| | Pin 1 | Pin 2 | Pin 3 | Pin 4 |
|---|---|---|---|---|
| J3, debug (SWD) | GND | 3.3 V, straight from the rail | SWDIO | SWCLK |
| J4, serial (UART) | GND | 3.3 V, only with JP1 bridged | TX | RX |

With the USB socket on the left, pin 1 is the right-hand pin. On revision A it was the left-hand one. TX is the chip's
output, so it goes to your adapter's RX.

- J3 pin 2: set the debug probe to read it, never to supply it.
- J4: 3.3 V serial adapters only. With this board off, U2's pins can take 4.0 V.

## Firmware

Send the SHT4x soft reset (0x94) once at start. `reports/erc-waivers.md`, W2, says why.
