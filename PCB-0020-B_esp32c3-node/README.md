# PCB-0020-B esp32c3-node

Wi-Fi and Bluetooth LE sensor board with an ESP32-C3 module, a BME280 (temperature, humidity and air pressure), a LiPo
charger and a Qwiic socket, 36.8 x 44 mm, 2 layers. The module's antenna stands 5.4 mm past the top edge.
It does the same job as [PCB-0020-A](../PCB-0020-A_esp32c3-node). B fixes the faults that later checks found in A.

Nobody has built a B yet.

## What changed from A

| What | A | B |
|---|---|---|
| A battery plugged in backwards | puts -4.2 V on the charger U2, which takes -0.3 V | Q2 and Q3 cut it off |
| "+" and "-" beside the battery socket J2 | not printed | printed |
| Current drawn from USB | no limit | U6, TPS25200, limits it to 0.71 to 0.91 A |
| Picking USB or battery | Q1 and D3 | U7, LM66200 |
| Surge clamp D1 on the USB supply | SMF5.0A | SMF6.0A |
| Static protection on CC1, CC2, SDA, SCL and J4 | none | D4 and D11 to D14, PESD5V0U2BT |
| 3.3 V pin of the Qwiic socket J3 | straight from U3 | through U8, LM66100, which blocks current coming back |
| Battery charging current | 196 mA | 100 mA |
| Ground vias beside the regulator U3 | none | four |
| From U3 to the sensor U5 | 19.9 mm | 42.5 mm |
| Header J4 | IO0 IO1 IO2 IO4 IO5 IO8 IO20 IO21, on the right | IO0 IO1 GND IO4 IO5 GND IO20 IO21, on the left |
| Header J5 | USB 5 V, battery, 3.3 V, GND, on the left | 5 V, GND, GND, 3.3 V, on the right |
| Vias in soldered pads | 6 | none |
| Finish of the pads | lead-free HASL | ENIG, which is flatter under J1's and U5's small pads |
| "HOT" beside U2 and U3 | not printed | printed |
| Size | 26 x 38 mm | 36.8 x 44 mm |
| Simulations | none | twelve, in `kicad/sims/` |

The module's pins do the same jobs as on A, so code for A needs no changes. IO2 and IO8 no longer reach J4.

## Checks, 2026-12-29

| Check | A | B |
|---|---|---|
| Schematic rules (erc) | 0 | 0 |
| A simulation where one is needed (sim_due) | 2 failures | 0 |
| The simulations' results (sim) | none to run | 0 failures, 6 warnings |
| Placement (place) | 0 | 0 |
| Supply copper (power_route) | 0 failures, 18 warnings | 0 failures, 2 warnings |
| Routed board (drc_routed) | 0 | 0 |
| Full verification (verify) | 50 failures, 122 warnings | 0 failures, 34 warnings |
| JLC manufacturing (dfm) | 0 failures, 15 warnings | 0 failures, 15 warnings |

The numbers for A come from running today's checks on it. `architecture/decisions.md` says why each of B's warnings
stays.

Another agent, who didn't draw the board, read the schematic, the layout and the order files on 2026-12-29. They found no
errors in them. They did find mistakes in this page, and those are fixed. Since then "HOT" was printed beside U3 and the
finish was changed to ENIG. The copper, the holes and the parts are the ones they read (`reports/review-board.md`).

## Before you order

- `fab/README.md` has the order notes. Send the files in `fab/panel/`. The sensor U5 can't be washed.
- The brief says economy assembly at JLC. Neither A nor B can have it: JLC sells U1 and U5 for Standard only.
- The brief says about the size of a XIAO, 21 x 17.8 mm. B has 4.3 times that area. The battery guard, U6, the
  clamps and the distance between U5 and the warm parts took the room.
- JLC had every part for five boards on 2026-12-29.
- Our estimate is USD 215 for five assembled boards before shipping, without the extra for ENIG. JLC will charge more:
  for bare boards their price has been two to three times our table's.

## Test the first board before you connect a battery

Use a bench supply in place of the battery, with its current limit at 0.5 A. Always connect it at 0 V and then turn it
up slowly. A supply that is already on rings in long leads. With a metre of lead, the battery rail can go over U7's 6 V
limit, and Q3's gate over its 12 V (simulated).

Measure the battery rail on the right-hand pad of C2 against the left-hand one, with the USB socket at the bottom.

1. Leave USB out. Connect the supply to J2 backwards and turn it up to 4.2 V. While the supply is under 1.5 V, the rail
   can dip to -0.4 V. If it's still negative at 2 V, stop.
2. Leave the supply as it is and plug USB in. The rail should stay between 0 and 0.2 V. The red LED may light.
3. Take USB out, turn the supply down to 0 V and turn the plug round. Turn the supply up to 4.2 V. The rail should read
   about 4.2 V.
4. Unplug the supply and power the board from USB. Turn the radio on, take 0.1 A from J3 and measure how hot U3 gets.

## Using it

- **The battery is one LiPo cell with its own protection circuit.** Match its + and - to the print beside J2. Shops wire
  these plugs both ways round. The guard has only been simulated, with a 4.2 V cell. A cell under 2 V may not trip it.
- **Feed the board by USB or J2 only.** J3 and J5 give power out.
- **Unplug J4 before you switch the board off.** A USB-to-serial adapter that is still on pushes 3.3 V into IO20. While
  the board is off, U1 may get 0.3 V there at most.
- **Use a 5 V USB supply.** A faulty one that stays at 9 V will probably destroy D1.
- **J3 is for 3.3 V boards, up to 100 mA.** In a room at 40 °C keep it under 80 mA. With 100 mA and 5.5 V from USB, U3
  would reach about 134 °C (simulated), and it is made for 125 °C.
- **40 °C is about the warmest room it can take** with the radio on all the time, 0.1 A on J3 and a battery charging. The
  board under U1 gets to about 80 °C then (worked out, not measured), and Espressif's limit is 85 °C. Air inside a case
  is warmer than the room.
- **If the board on J3 has its own supply, cut the red 3.3 V wire in the cable.** With that wire in, U3 may have to run
  both boards. If you then pull this board's USB with no battery in, the other board keeps this one running, and U3 gets
  0.48 V the wrong way (simulated). Its limit is 0.3 V.
- **Switch both boards on and off together too, even with the red wire cut.** With only the other one on, its pull-ups
  put 0.54 V on this board's 3.3 V (simulated), and the limit is 0.3 V.
- **The other board must run on 3.3 V, 5 % either way.** 5 V from it can destroy U1 and U5.
- **J5 has no key.** A plug turned round puts 5 V on the other board's 3.3 V pin. J5's 5 V is there only with USB in.
- **The radio needs 3.54 V or more at J2 while it sends,** with 0.1 A on J3. Below that the 3.3 V rail drops under 3.0 V,
  and Espressif doesn't promise that the module works.
- **Pulling USB out with a nearly flat battery can dip the 3.3 V rail** to 2.62 V for under a millisecond (simulated). The
  module resets itself at 2.51 V.
- **While a battery charges, the radio can pull 0.55 A from USB for a few milliseconds.** A plain USB port only
  has to give 0.5 A.
- **Charge between 0 and 45 °C.** Nothing on the board measures the cell's temperature.
- **Keep metal, wires and the battery away from the antenna.** Espressif asks for 15 mm all round it, inside a case too.
- **U5 reads about 13 °C too high while the radio is on all the time,** on USB with 0.1 A on J3. With a battery charging
  as well it's about 16, and on a battery with J3 empty about 7. We worked these out and haven't measured them. The real
  numbers can be a third lower or half as high again, depending on the air round the board. Let the radio sleep between
  readings: then the board adds about 0.1 °C. Check U5 against a second thermometer on the first board.

## Pins

| What | Pin |
|---|---|
| SDA and SCL, shared by U5 and J3 | IO6 and IO7 |
| U5's I2C address | 0x76 |
| Battery voltage, halved | IO3 |
| Green LED D10 | IO10, high turns it on |
| BOOT button SW2 | IO9 |
| USB D- and D+ | IO18 and IO19 |

- IO20 is the serial input. With nothing on J4 it floats, so turn on its pull-up in your code.
- IO21 is the serial output. The module prints its start-up messages on it.
- Wait 0.4 s after a battery goes in before you read IO3. The reading can be 0.1 V off, plus the chip's own error.
- The I2C bus runs at 100 kHz with up to 200 pF on it, which is about half a metre of Qwiic cable and one more board. For
  400 kHz over a cable, the other board needs pull-ups too.

The pin names of J4 and J5 are printed on the back. Pins are numbered from the square pad.

| | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| J4, on the left, pin 1 at the top | IO0 | IO1 | GND | IO4 | IO5 | GND | IO20 | IO21 |
| J5, on the right, pin 1 at the bottom | 5 V | GND | GND | 3.3 V | | | | |

The sums behind the part values are in `design/calcs.yaml`. The routing work and the logs of the first design are in
[A's folder](../PCB-0020-A_esp32c3-node).
