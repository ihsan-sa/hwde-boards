# PCB-0015-B g0-sense

USB-C temperature and humidity board with an STM32G030, an SHT40 sensor and a Qwiic socket, 52 x 40 mm, 2 layers.
It does the same job as [PCB-0015-A](../PCB-0015-A_g0-sense). B fixes the faults that newer checks found in A.

No B board has been built or measured.

## What changed from A

| What | A | B |
|---|---|---|
| Size | 35.8 x 28.3 mm | 52 x 40 mm |
| 3.3 V copper round the regulator U1 | 286 mm² | 717 mm² |
| How much U1 heats up at 300 mA, worked out | 59 °C | 42 °C. Our limit is 45 °C |
| From U1 to the sensor U3 | 18 mm | 33 mm |
| From C10 and C11 to U2's supply pin, along the copper | 63.5 and 59.4 mm | 2.2 and 3.8 mm |
| Surge clamp D1 on the USB supply | SMF5.0A, before the fuse F1 | SMF6.0A, behind F1 |
| Static protection on CC1, CC2, J2, J3 and J4 | none | D3, D11, D12 and D13, PESD5V0U2BT |
| 3.3 V pin of the Qwiic socket J2 | straight from U1 | through U4, LM66100, which blocks current coming back |
| 3.3 V pin of the UART header J4 | always live | live only after you bridge JP1 |
| Headers J3 and J4, not fitted | plain pin rows | Molex KK 254 (22-27-2041). The plug goes in one way |
| Pin names printed at J3 and J4 | pins 1 and 4 | all of them |
| Pin 1 (GND) of J3 and J4, with the USB socket on the left | left end | right end |
| Vias in soldered pads | 8 | none |
| Order code of U2 | STM32G030F6P6 | STM32G030F6P6TR, the same chip |
| Order code of U3 | SHT40-AD1B-R2 | SHT40-AD1B-R3, the same chip |
| Simulations | none | five, in `kicad/sims/` |

The USB socket, the pin order of the headers and the firmware's pins are the same as on A.

## Checks, 2026-12-29

| Check | A | B |
|---|---|---|
| Schematic rules (erc) | 0 | 0 |
| A simulation where one is needed (sim_due) | 1 failure | 0 |
| The simulations' results (sim) | none to run | 0 failures, 2 warnings |
| Placement (place) | 0 | 0 |
| Supply copper (power_route) | 0 failures, 2 warnings | 0 |
| Routed board (drc_routed) | 1 failure | 0 |
| Full verification (verify) | 10 failures, 36 warnings | 0 failures, 22 warnings |
| JLC manufacturing (dfm) | 0 failures, 4 warnings | 0 failures, 7 warnings |

The numbers for A come from running today's checks on it. `architecture/decisions.md` says why each of B's warnings
stays.

One of A's failures was a wrong number in the file the checks read, `kicad/constraints.json`. It gave the fuse F1's trip
current, 1.5 A, as the current it carries all the time. B's file says 0.5 A, the least a USB port has to offer. F1 is the
same part on both boards.

Another agent reviewed the schematic and the finished board on 2026-12-29 and found no errors. The 10 warnings are in
`reports/review-schematic.md` and `reports/review-board.md`, and the ones that matter to you are below.

## Before you order

- The brief asked for roughly 35 x 25 mm or smaller. B has 2.4 times that area. U1's copper, the clamps and the bigger
  headers took the room.
- `fab/README.md` has the notes JLC needs. The sensor U3 can't be washed.
- The brief asked for the cheap HASL finish. J1's contacts are 0.5 mm apart and HASL can bridge them. ENIG is flatter
  and costs more.
- JLC had every part for five boards on 2026-12-28.
- Our estimate is USD 69 for five assembled boards before shipping. JLC will charge more: for bare boards their price
  has been two to three times our table's.

## Using it

- **Use a 5 V USB supply.** Nobody has tried a wrong adapter on this board. A faulty 9 or 12 V one will probably destroy
  D1. F1 is rated 16 V, so 20 V is too much for it.
- **J2 is for 3.3 V boards, up to 100 mA.** U1 gives 300 mA for everything. With 5 V on J2's supply pin, this board's
  3.3 V goes too high for its chips.
- **If the board on J2 has its own supply, unplug J2 before you unplug USB,** or switch both off together. If USB goes
  first, the other board keeps this one running and puts about 2.7 V on the USB socket (simulated). Nothing goes over a
  limit, but a USB-C charger may not start again until you unplug J2.
- **Switch both boards on together too.** With only the other one on, J2 doesn't power this board, but its pull-ups put
  0.48 V on SDA and SCL here, and the limit is 0.3 V.
- **The other board's 3.3 V must be within 5%.** If it is higher than ours, this board can follow it up, and U2 and U3
  are made for 3.6 V at most. Up to 1 A can flow into J2 before U4 stops it.
- **J3 pin 2 is joined straight to the 3.3 V rail.** Set your debug probe to read this pin, never to supply it.
- **Use a 3.3 V serial adapter on J4, never a 5 V one.** With this board off, U2's pins can take 4.0 V.
- **J4's 3.3 V pin is off.** Bridge JP1 to turn it on. Leave JP1 open if your serial adapter drives that wire.
- **No washer on the bottom left screw (H4),** with the USB socket on the left. The 3.3 V copper starts 2.33 mm from the
  middle of the hole, and an M2 washer reaches 2.5 mm.
- **U3 reads high, because U1 warms the board:** by about 8 °C at 300 mA, 3 °C with 100 mA on J2, and 0.5 °C with
  nothing on J2. We worked these out. Check them against a second thermometer on the first board.

B's order files are in `fab/`, and the sums behind its part values are in `design/calcs.yaml`. The routing work and the
logs of the first design are in [A's folder](../PCB-0015-A_g0-sense).
