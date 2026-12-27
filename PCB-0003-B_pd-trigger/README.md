# PCB-0003-B pd-trigger

USB-C PD trigger, 5 A / 100 W bench board, 48 x 30 mm, 2 layers, 2 oz copper. It works like
[PCB-0003-A](../PCB-0003-A_pd-trigger), which was ordered. B adds static protection on the two CC lines and
fixes the 38 faults that newer checks found in A.

No B board has been built or measured.

## What changed from A

| What | A | B |
|---|---|---|
| Static protection on CC1 and CC2 | none | D7, Nexperia PESD5V0S2BT |
| AUX header J3 | 1 A | 0.75 A. Its fuse F1 holds 1 A at 25 °C and 0.77 A at 50 °C |
| Spacing between copper | from 0.1525 mm | at least 0.16 mm, JLC's 2 oz limit |
| Thin signal tracks | 0.20 mm | 0.18 mm |
| 5 A path | one wide pour | the pour runs round D7 in two arms, 1.89 and 2.08 mm wide. 5 A needs 1.75 mm |
| J1's four wide end pads | 1.15 mm long, 0.18 mm from the peg holes | 1.07 mm long, at least 0.25 mm away |
| Copper pours | filled to 0.1524 mm | refilled to 0.16 mm |
| Solder paste on U1's and D1's big pads | one opening, over the vias | small windows beside the vias |
| Footprint outlines | smaller than the pads on 28 parts | at least 0.25 mm clear of every pad |
| Front silkscreen at J3 | `AUX` `1A MAX` | `AUX` `0.75A MAX` |
| Part names on the front | 13 sit beside another part, `R12` over R13 for one | each sits by its own part |
| Back silkscreen | no board number | PCB-0003 REV B |

Every part that was on A is in the same place on B. The footprint edits are in `lib/EDITS.md`.

## Checks, 2026-12-26

| Check | A | B |
|---|---|---|
| Schematic rules (erc) | 0 | 0 |
| Routed board (drc_routed) | 4 failures | 0 |
| JLC manufacturing (dfm) | 49 failures | 0 failures, 22 warnings |
| Placement (place) | not run | 0 failures, 1 warning |
| Full verification (verify) | 38 failures | 0 failures, 72 warnings |

The numbers for A come from running today's checks on it.

## Before you order

- JLCPCB can make the bare board. It can't fit two of the parts: on 2026-12-26 it listed U1 (CH224K) as no longer
  manufactured, and it had no J1 (USB4105-GF-A-120). Buy those two somewhere else and solder them by hand.
- That day Digi-Key, Mouser and Newark had J1. None of them sells U1. Small sellers on AliExpress and Amazon still
  had it, and nobody has checked that theirs is genuine.
- J1 also comes with shorter pegs, 0.60 mm instead of 1.20 mm: USB4105-GF-A-060, LCSC C3025063. It fits the same pads
  and JLCPCB had 709 that day, but the shorter pegs hold less well.
- Don't put a CH224A in U1's place on this board. With SW1 at 15V it asks for 20 V, and at 20V it asks for 28 V, but D1
  is made for 22 V. WCH's manual also changes five resistors for that swap.
- Eight vias sit in pads that get soldered, as on A. They can draw solder away from the joint. `fab/VIA-FILL.md` lists
  them. Ask JLC to fill and cap those vias, or check the eight joints by eye.
- Try all five voltages on the first board, with the cable both ways up. D7 adds up to 45 pF to each CC line, and WCH
  doesn't publish how much U1 has. If a voltage only works with D7 off, leave D7 off.

B's order files are in `fab/`. The routing work, the logs and the design document for the circuit are in
[A's folder](../PCB-0003-A_pd-trigger).
