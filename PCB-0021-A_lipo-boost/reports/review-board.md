### Reference design and licence

This board is a from-scratch recreation of Adafruit's PowerBoost 1000C (designed by Limor Fried / Ladyada for Adafruit Industries; repository github.com/adafruit/Adafruit-PowerBoost-1000C). The original is published under Creative Commons Attribution-ShareAlike 3.0 Unported (CC BY-SA 3.0). This design was made from the short brief and the datasheets; no Adafruit schematic or board file was copied, so it is not a derivative of those files. The original is credited here as the reference. If any file of the original is ever adopted, the result must carry attribution and be released under CC BY-SA 3.0 or a compatible licence.

### What is the same as the PowerBoost 1000C

- A load-sharing charger: USB 5 V charges a 1S LiPo at 0.49 A, and the output keeps running while USB is plugged in.
- A 5 V / 1 A synchronous boost from the cell.
- An EN pin on a header that turns the output off when pulled low.
- A low-battery LED (LBO), plus charge and done LEDs.
- USB-A output socket, JST-PH 2-pin battery connector (pin 1 = +, as on the original), micro-B USB input, a 7-pin 2.54 mm header (GND, BAT, VS, 5V, LBO, EN, spare GND).
- Two copper layers.

### What differs, and why

Stock and prices in this list are from 2026-10-01.

- Charger: TI BQ24074RGTR (QFN-16 3x3, about 1,066 in stock, $1.23 each) instead of Microchip MCP73871 (QFN-20 4x4, about 112 in stock, $2.79). The BQ24074 holds the system rail at a fixed 4.4 V, so the boost always boosts and never passes USB through to the USB-A socket.
- Boost: TI TPS61023DRLR (SOT-563, about 41,700 in stock, $0.27 at 5) instead of TI TPS61090RSAR (QFN-16 4x4, $2.85). It is about a tenth of the price. It has no low-battery comparator, so a separate 3.3 V voltage detector (U3, MSXC61CN3302MR) drives the LBO output.
- Output voltage: 5.00 V (200 k / 27 k feedback divider), 4.79 to 5.22 V with U2's reference and both resistors at their worst. USB-A allows 4.75 to 5.25 V. Adafruit's is about 5.2 V by design, sagging toward 5.0 V.
- Inductor: 1 uH (4 A or better saturation) instead of 6.8 uH.
- Cell temperature input: a fixed 10 k resistor, since a JST-PH pack has no thermistor. The original has a fixed 15 k as drawn. No cell over-temperature cutoff on either.
- No reverse-battery FET and no PTC / eFuse on the 5 V output; a silk warning instead. A third-party JST pack wired backwards can still damage the board. Both choices are provisional (see the open items below).
- Size: 53.9 x 38.8 mm, against about 36 x 23 mm for the original (the original's size is from the product page and is not verified here). Ours is above the roughly 40 x 30 mm soft target in the requirements (a relaxable target, not a hard cap); the outline was fitted to the placed parts and not shrunk further.
- Assembly: all 33 parts are JLCPCB-assembled, and every IC is a JLC Extended part.
- Charging while full load is drawn: about 0.1 A reaches the cell inside the 1.34 A input limit (the boost draws about 1.24 A at 4.4 V). The original behaves the same way with its 1.8 A cap.

### Open items for the owner

One check fails without an exception (reports/verify-waivers.json). An agent proposed it on 2026-10-01 and corrected its figures on 2026-12-27. It is PROVISIONAL: nobody has approved it, and the verify gate passes only with it.

- **U1 gets too hot (check_thermal).** At 5.0 V in, with a 3.4 V cell and a small load on the output, U1 turns 1.3 W into heat (TI's equation 11, SLUS810N p.42). The check puts U1 at about 84 C over the room. This board declares 40 C. With nothing on the output it is 0.79 W and about 51 C.
  - What happens: at 125 C inside, U1 lowers its own charge current (p.28), so an empty cell charges slower. By these sums that starts in a room of 41 C with a load on the output. From a USB supply that gives 5.25 V it is 1.6 W, and that starts at 20 C. TI advises against relying on this in normal use (p.42).
  - More copper does not fix it on a board this size. With the most copper the check counts on 2 layers it gives about 50 C. To reach 40 C it asks for about 2138 mm2 of ground on both sides, and the whole board is about 2090 mm2.
  - R3 was 1 k until 2026-12-27: 0.89 A, 1.7 W and about 109 C over the room. It is 1.8 k now. A still higher R3 charges slower and runs cooler.

Known limits, found by hand on 2026-12-27:

- With a full, strong cell and C3 at 20 % under its value, plugging the cell in can lift U1's BAT pin to 5.10 V. Its limit is 5 V. C3 is 22 uF for this reason (it was 10 uF).
- J2 and the PH plug are rated 2 A. An almost empty cell gives all of that at 1 A out.
- The five simulations (kicad/sims) cover the jump on VBAT when a cell is plugged in, what the resistors around U1, U2 and U3 set, and the current in L1 and the ripple on +5V at 1 A out with a 3.0 V cell. U2's control loop is not simulated, so nothing here says how far +5V moves when the load changes.
- Nobody has built this board.

Warnings left as they are, none of them waived (15 from verify, 4 from dfm; the other 7 dfm findings are notes on the same resistors):

- U2 sits 11 mm from U1 on the same ground copper, so U1 warms it too.
- C14 to U2's pin 3 is a loop of about 4.8 nH, and the check asks for 3 nH.
- J3: LBO and EN have no ESD clamp. +SYS and +5V are bare outputs, so nothing may feed power into them. The header has no key, and a plug put on one pin over shorts the cell.
- J2 has no fuse. Use a cell with its own protection circuit.
- One 0.6 mm jog on +5V. Two of the board's track width rules can never fire.
- D1, D2, J3 and J4 have no ratings read from a datasheet. J1, J2, R5, R6, R7, R8 and R9 were rated from the shop's listing. The check could not read the 3D models of J1, J2, J3 and J4.
- Ten 0603 resistors (R1 to R9 and R11) have more copper on one end than on the other, so one could stand up in the oven. J1 has two plated slots of 1.1 x 0.7 mm, shorter than JLC likes.

The earlier provisional P2 decisions also wait on the owner: no fuse or TVS at the input, no reverse-battery FET, no 5 V limiter, and the 0.49 A charge current. It can reach 0.55 A, which is 1C for a 550 mAh cell. A smaller cell needs a higher R3. R4 stops a charge after 6.7 hours at the least, 9.1 typically, which is enough for a cell of about 2.5 Ah. If it stops one, the orange LED flashes until USB is unplugged and plugged in again.

### Route style

The route style check finds 85 track segments, 0 arcs and 0 off-angle segments. It raises one warning, a 0.6 mm sidestep on +5V (F.Cu, near 57.5, 35.3). Style score 0.988. It has no electrical effect.
