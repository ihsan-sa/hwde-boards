# ERC waivers PCB-0021-A
ERC gate passed with 0 failing. The review warnings (no input fuse/TVS, no reverse-battery FET, no 5 V limit, timer spread) are accepted per the PROVISIONAL P2 decision 'no PTC/eFuse on 5V, no reverse-battery FET'; see review-schematic.json.

## P8 verify waivers (PROVISIONAL; the list itself is reports/verify-waivers.json)
- U1 thermal (check_thermal, 1.7 W -> about 109 C over the room, 40 C declared). Agent-proposed 2026-10-01, figures corrected 2026-12-27, not approved by anyone. The best 2-layer board would give about 65 C by the same check. At 125 C inside, the BQ24074 lowers its own charge current. Risk: slower charging of an empty cell in a warm room or with a load on the output.
- Four check_current waivers from 2026-10-01 were taken out on 2026-12-27. The board has changed since and they match no finding: U1 has 5 thermal vias now, and the necks on +SYS and GND no longer come up.
- The warnings that are left, none of them waived, are listed in reports/review-board.md.
