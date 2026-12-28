# Do not order from this folder (checked 2026-12-28)

[PCB-0003-B](../../PCB-0003-B_pd-trigger) replaces this board. It fixes the faults below and passes its checks. Order that one.

The gerbers match the board, so they carry its faults:

- Four pads of J1 are 0.18 to 0.21 mm from its peg holes. The board's own limit is 0.25 mm (`drc_routed`, 4 findings).
- 49 gaps between copper are 0.152 to 0.158 mm. JLC's limit for 2 oz copper is 0.16 mm (`dfm`, 49 findings).
- CC1 and CC2 on J1 have no ESD protection (`verify`).

The verify gate fails with 40 findings on the checks of 2026-12-28. The passes saved in `reports/` are from older checks.
