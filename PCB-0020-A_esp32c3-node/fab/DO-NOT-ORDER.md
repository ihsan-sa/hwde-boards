# Do not order from this folder (checked 2026-12-29)

Order revision B instead, from `../../PCB-0020-B_esp32c3-node/fab`. It fixes the faults below.

The gerbers here match this board. These block the order:

- Nothing protects the board from a battery wired backwards. The design accepted that only with a "+" printed beside pin 1 of J2 (`reports/erc-waivers.md`, item 3). The silkscreen has no "+" there.
- U3, the 3.3 V regulator, has no vias to GND. The design asks for at least 2 (item 4 in the same file).
- CC1 and CC2 on the USB-C socket (J1) have no ESD protection.
- One open via sits under the solder paste of U1's ground pad. Order filled and capped vias, or move the paste off it.

The verify gate fails with 50 findings on the checks of 2026-12-28:

- 4 are the vias, the two CC pins and the paste above.
- 38 are courtyards drawn smaller than their pads.
- 6 are about track shape: 5 on USB, 1 on GND. Nobody has sorted them yet.
- 2 ask to compare the pads of U2 and U5 with their datasheets. Nobody has done that yet.

`reports/verify_all.json` is from older checks.
