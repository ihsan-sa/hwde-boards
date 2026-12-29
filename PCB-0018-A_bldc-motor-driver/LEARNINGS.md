# LEARNINGS - PCB-0018-A_bldc-motor-driver (workspace learnings)

Workspace-local. Every entry gets a date, tags (stage tag first: P0-P10), and a
one-line claim as its title. `learnings.py compile --workspace PCB-0018-A_bldc-motor-driver` turns new
entries into `learnings/queue.yaml`; the `promote` verb rules on them.
Research tasks (research.py close) append their entries here automatically.

## 2026-09-27 [P2][research][knowledge][block:gate_driver] research task block-gate-driver-bootstrap-1: 4 verified record(s) for block:gate_driver
Gap: research block 'gate-driver-bootstrap': produce its coverage checklist, then populate it
Operating point: {"board_layers": 4, "edge_ns": 50, "fsw_khz": 25, "pdiss_w": 0.1, "source_kind": "dc-input", "switching_kind": "hard", "vin_v": 28, "vout_v": 12}
Missing classes: coverage-checklist

Verified records (second reader signed). Promotion = the research verb's promote step (copies record + sources into the library), then the queue ruling with kind knowledge_record targeting reference/knowledge/records/<id>.yaml, then the owner's approval block:
- gate-driver-bootstrap-cboot-sizing [selection] PCB-0018-A_bldc-motor-driver/research/records/gate-driver-bootstrap-cboot-sizing.yaml
- gate-driver-bootstrap-charge-loop [power-loop, decoupling] PCB-0018-A_bldc-motor-driver/research/records/gate-driver-bootstrap-charge-loop.yaml
- gate-driver-bootstrap-gate-routing [emi, power-loop] PCB-0018-A_bldc-motor-driver/research/records/gate-driver-bootstrap-gate-routing.yaml
- gate-driver-bootstrap-gvdd-bypass-ratio [decoupling] PCB-0018-A_bldc-motor-driver/research/records/gate-driver-bootstrap-gvdd-bypass-ratio.yaml
Draft coverage checklist(s) for the owner to approve:
- gate-driver-bootstrap PCB-0018-A_bldc-motor-driver/research/checklists/gate-driver-bootstrap.yaml (4 classes)
Sources (quarantined, sha-pinned in the task ledger):
- research/sources/drv8300.pdf tier vendor-layout sha256 bb467652a531 <https://www.ti.com/lit/ds/symlink/drv8300.pdf>
- research/sources/slua887a.pdf tier vendor-appnote sha256 2b4478dc5ce8 <https://www.ti.com/lit/an/slua887/slua887.pdf>
Task file: PCB-0018-A_bldc-motor-driver/research/tasks/block-gate-driver-bootstrap-1.json

## 2026-09-27 [P2][research][knowledge][block:sensing] research task block-current-sense-shunt-1: 7 verified record(s) for block:sensing
Gap: research block 'current-sense-shunt': produce its coverage checklist, then populate it
Operating point: {"board_layers": 4, "bw_khz": 400, "gain_vv": 20, "iout_a": 10, "ipeak_a": 20, "rshunt_mohm": 3}
Missing classes: coverage-checklist

Verified records (second reader signed). Promotion = the research verb's promote step (copies record + sources into the library), then the queue ruling with kind knowledge_record targeting reference/knowledge/records/<id>.yaml, then the owner's approval block:
- current-sense-shunt-constraints-emission [constraints-emission] PCB-0018-A_bldc-motor-driver/research/records/current-sense-shunt-constraints-emission.yaml
- current-sense-shunt-csa-bypass [decoupling] PCB-0018-A_bldc-motor-driver/research/records/current-sense-shunt-csa-bypass.yaml
- current-sense-shunt-diff-pair-routing [diff-pair, emi] PCB-0018-A_bldc-motor-driver/research/records/current-sense-shunt-diff-pair-routing.yaml
- current-sense-shunt-filter-series-r [emi, selection] PCB-0018-A_bldc-motor-driver/research/records/current-sense-shunt-filter-series-r.yaml
- current-sense-shunt-kelvin-taps [return-path] PCB-0018-A_bldc-motor-driver/research/records/current-sense-shunt-kelvin-taps.yaml
- current-sense-shunt-lowside-placement [power-loop, return-path] PCB-0018-A_bldc-motor-driver/research/records/current-sense-shunt-lowside-placement.yaml
- current-sense-shunt-selection-ladder [selection] PCB-0018-A_bldc-motor-driver/research/records/current-sense-shunt-selection-ladder.yaml
Draft coverage checklist(s) for the owner to approve:
- current-sense-shunt PCB-0018-A_bldc-motor-driver/research/checklists/current-sense-shunt.yaml (7 classes)
Sources (quarantined, sha-pinned in the task ledger):
- research/sources/ina240.pdf tier vendor-layout sha256 c9d26e72ebdb <https://www.ti.com/lit/ds/symlink/ina240.pdf>
- research/sources/slva959b.pdf tier cross-vendor sha256 89adbce11092 <https://www.ti.com/lit/an/slva959b/slva959b.pdf>
Task file: PCB-0018-A_bldc-motor-driver/research/tasks/block-current-sense-shunt-1.json

## 2026-09-27 [P2][research][knowledge][block:power_in] research task block-reverse-polarity-fet-1: 6 verified record(s) for block:power_in
Gap: research block 'reverse-polarity-fet': produce its coverage checklist, then populate it
Operating point: {"board_layers": 4, "integration_kind": "controller", "iout_a": 12.2, "pdiss_w": 0.4, "source_kind": "dc-input", "vin_v": 28}
Missing classes: coverage-checklist

Verified records (second reader signed). Promotion = the research verb's promote step (copies record + sources into the library), then the queue ruling with kind knowledge_record targeting reference/knowledge/records/<id>.yaml, then the owner's approval block:
- reverse-polarity-fet-conduction-thermal-budget [thermal] PCB-0018-A_bldc-motor-driver/research/records/reverse-polarity-fet-conduction-thermal-budget.yaml
- reverse-polarity-fet-constraints-emission [constraints-emission] PCB-0018-A_bldc-motor-driver/research/records/reverse-polarity-fet-constraints-emission.yaml
- reverse-polarity-fet-controller-gate-vcap-placement [decoupling] PCB-0018-A_bldc-motor-driver/research/records/reverse-polarity-fet-controller-gate-vcap-placement.yaml
- reverse-polarity-fet-current-path-copper [power-loop, thermal] PCB-0018-A_bldc-motor-driver/research/records/reverse-polarity-fet-current-path-copper.yaml
- reverse-polarity-fet-nfet-and-tvs-selection [selection, inrush] PCB-0018-A_bldc-motor-driver/research/records/reverse-polarity-fet-nfet-and-tvs-selection.yaml
- reverse-polarity-fet-no-blocking-for-regen-load [selection] PCB-0018-A_bldc-motor-driver/research/records/reverse-polarity-fet-no-blocking-for-regen-load.yaml
Draft coverage checklist(s) for the owner to approve:
- reverse-polarity-fet PCB-0018-A_bldc-motor-driver/research/checklists/reverse-polarity-fet.yaml (6 classes)
Sources (quarantined, sha-pinned in the task ledger):
- research/sources/lm74500-q1.pdf tier vendor-layout sha256 9468bb5e0c1f <https://www.ti.com/lit/ds/symlink/lm74500-q1.pdf>
- research/sources/and90146-d.pdf tier cross-vendor sha256 5dbcd17d1f30 <https://www.onsemi.com/download/application-notes/pdf/and90146-d.pdf>
Task file: PCB-0018-A_bldc-motor-driver/research/tasks/block-reverse-polarity-fet-1.json

## 2026-09-27 [P2][research][knowledge][block:power_stage] research task block-half-bridge-inverter-1: 2 verified record(s) for block:power_stage
Gap: research block 'half-bridge-inverter': produce its coverage checklist, then populate it
Operating point: {"board_layers": 4, "edge_ns": 50, "fsw_khz": 25, "integration_kind": "controller", "iout_a": 10, "ipeak_a": 20, "pdiss_w": 2.3, "rectifier_kind": "sync", "source_kind": "dc-input", "switching_kind": "hard", "vin_v": 28}
Missing classes: coverage-checklist

Verified records (second reader signed). Promotion = the research verb's promote step (copies record + sources into the library), then the queue ruling with kind knowledge_record targeting reference/knowledge/records/<id>.yaml, then the owner's approval block:
- half-bridge-inverter-leg-hot-loop [power-loop, decoupling] PCB-0018-A_bldc-motor-driver/research/records/half-bridge-inverter-leg-hot-loop.yaml
- half-bridge-inverter-thermal-copper-vias [thermal, thermal-via] PCB-0018-A_bldc-motor-driver/research/records/half-bridge-inverter-thermal-copper-vias.yaml
Refuted (left draft, not promotable):
- half-bridge-inverter-switch-node-damping: envelope vin_v 10-48V is unsupported: tiduf36a.pdf p1/p2 state the design operates 5V to 21V (18V nominal) with 40V-rated FETs (p5); no cited page mentions 48V or a 60V FET class, so the upper bound is an invented extrapolation, not a source-derived scaling limit. Rule content itself (snubber/Rg/loop) matches p26-27 SLVA959B and p5/p17 TIDUF36A verbatim.
Draft coverage checklist(s) for the owner to approve:
- half-bridge-inverter PCB-0018-A_bldc-motor-driver/research/checklists/half-bridge-inverter.yaml (5 classes)
Sources (quarantined, sha-pinned in the task ledger):
- research/sources/slva959b.pdf tier vendor-appnote sha256 89adbce11092 <https://www.ti.com/lit/an/slva959b/slva959b.pdf>
- research/sources/tiduf36a.pdf tier vendor-layout sha256 1855b9a45799 <https://www.ti.com/lit/ug/tiduf36a/tiduf36a.pdf>
Task file: PCB-0018-A_bldc-motor-driver/research/tasks/block-half-bridge-inverter-1.json

## 2026-09-27 [P7][routing] route_critical false pass, KRT power timeouts and stitch_vias rollback on a 10 A board
- route_critical --only diff reported status "pass" for the three Kelvin current-sense pairs (ISNS_x_P/N) while routing nothing: each net is one net-tie pad (NT40x) plus one amp pin, unmatched_stub_pads() detaches the net-tie pads as stubs, the net is left with one pad, and KRT's already_routed is taken as success. Check diffpair_facts[].routed and the unconnected count, not the status. Fix belongs in hwde (a pair whose only far-end pads are net-tie pads should not detach them).
- KRT's per-call timeout (600 s default) is too short on a loaded box for a 16-net power pass; split with --only and raise --timeout-s.
- route_critical --only power timed out three times (600 s, 1500 s, and 1800 s at grid 0.1) on this 78 mm board at box load 60-140. Motor-driver phase, shunt and input nets went in as planes_gen region pours instead (constraints "planes" entries with "region" and "connect": "solid"), tied between F.Cu and B.Cu by stitch_vias area vias; for 10 A nets that is also the better copper.
- stitch_vias --nets GND fails its post-apply verify and rolls back: its area grid puts GND vias inside the NTMFS5C628NL drain tabs (pad 5, VM) and a few other foreign pads, the worker drops them, and the verify then misses them. The workaround was --dry-run, drop every via within 0.42 mm of a foreign pad's bbox, and apply the rest with route_edit. Stitching several nets in one call fails the same way.

## 2026-12-25 [P4][schematic][pinmux] HALL_C sits on PB10, a pin that is not 5 V tolerant
- `requirements.md:190-191` asks for 5 V-tolerant Hall and encoder inputs. HALL_C goes to U601 pin 22, PB10 (`kicad/gen/mcu.py:103`), whose structure is TT_a (`parts/C529355.json`, PB10): 4.0 V absolute maximum. Hall A, Hall B and the encoder lines are on FT pins.
- The pull-up R708 goes to +3V3, so an open-drain Hall sensor is fine. A sensor that drives its output to 5 V puts 5 V on PB10 through 100 ohm only (R705).
- Fix before ordering: move HALL_C to an FT pin (the firmware reads the Hall lines as plain inputs, `firmware/src/motor.c:39`, so any free one will do), or put a divider in front of PB10.
- Found by all 24 blind reviews in `projects/review-ways-a2764/`; the September review passed it by mistake ("the Hall/UART/encoder pins are FT", `reports/review-schematic.md:44`). Fixed 2026-12-25 (ac80e): HALL_C is on PA11 (U601 pin 33). This gives up TIM2's hardware Hall mode. Host tests pass; not tried on hardware.

## 2026-12-25 [P4][requirements][sensing] The brief asks for an NTC at the power stage; it is neither drawn nor recorded as dropped
- `brief/brief.md:29`: "an NTC at the power stage". `requirements.md` never mentions it, so every later check passed without it.
- The board has no temperature sensor near the FETs, so nothing trips on heat. PB1 (U601 pin 17) is free and can read one.
- Fix before ordering: add the NTC, or write in `requirements.md` that it is dropped and why.
- Found by all 24 blind reviews in `projects/review-ways-a2764/`. Fixed 2026-12-25 (ac80e): NCP18XH103F03RB (RT501) with a 10k pull-up (R518) and 100 nF (C525) on PB1. The firmware does not trip on over-temperature yet.

## 2026-12-25 [P4][gate_driver][firmware] Dead time is close to the switch-off time (estimate, not measured)
- The driver's dead time with R301 = 40.2k is 150 / 200 / 260 ns (min / typ / max, DRV8300 datasheet). Switch-off through the single 10 ohm gate resistor takes about 150 ns, up to 190 ns, by my estimate. The worst case overlaps.
- `firmware/config/fw_config.h:7` adds 100 ns "on top of the driver's own". The datasheet does not say that the two add up.
- `brief/brief.md:25` lists a turn-off path; none is drawn.
- At bring-up, look at both gates of one half-bridge before raising the supply. If it is tight: R301 = 100k (500 ns), or 400 ns in the firmware.
- Raised by 4 of the 24 reviews (Fable, on the board as drawn).

## 2026-12-25 [P4][io][firmware] Smaller gaps: the user button floats, the encoder lines have no pull-ups, the 5 V pins have no clamp
- User button: nothing pulls PC13 up. The drawing counts on the firmware's pull-up (`kicad/gen/mcu.py:87`), and the firmware counts on the board's (`firmware/src/board.c:48`). With the button released, the pin can read either way. Fix in the firmware: set PC13's pull-up, the way `firmware/src/console.c:156` does for the UART.
- Encoder lines: `requirements.md:190-191` promises pull-ups on all six sensor inputs, but only the three Hall lines have them. `kicad/gen/io.py:34-42` left the encoder lines without on purpose, for push-pull encoders. An open-collector encoder gives no high level. Fix: add them, or limit the requirement to push-pull encoders. If you add them, first look at PB4 (ENC_A): the reviewer says it can get the USB-C pull-down while the PWM runs, and I haven't checked that.
- 5 V pins (J701 pin 2, J702 pin 1): each has only its resettable fuse, while all eight signal lines have an ESD clamp. Add one clamp per connector, or record why not.
- Still open since September: how much current the board can carry for long. At 10 A per phase, 5 to 6 A of ripple goes into the bus capacitors, and `requirements.md:117-123` only guesses that C101 and C104 take 1 to 2 A each. There is still no datasheet for C106675 on file. Get it before stating a continuous rating.
- Checked, no fault: the FETs stay off while the MCU is in reset. The gate driver's inputs have built-in pull-downs of 120 to 280 kohm (DRV8300 datasheet, RPD_INHx and RPD_INLx).
- Found by the flow's own schematic reviewer on a copy of the board, one read of 26 minutes.
- 2026-12-29 (a59e5): the button is fixed. `firmware/src/board.c` now turns on PC13's pull-up before it first reads the pin. The firmware builds clean and the host tests pass; it hasn't run on a board. `fwe-manifest.json` still describes the build from before this change, so rebuild before you flash. The encoder lines and the 5 V pins are not fixed yet.

## 2026-12-25 [P6][dfm][clearance] The board was routed to a 0.13 mm gap, but JLC's 2 oz outer layers need 0.15 mm
- dfm showed 392 clearance findings. JLC's capabilities page gives 0.15 / 0.15 mm for 2 oz multilayer. The `.kicad_dru` had no outer-layer floor, so DRC passed the board at 0.13.
- Fixed (ac80e): added `aiee_outer_clearance_floor` (0.15), raised the hand `hv_scope_*` exceptions and the Default class to 0.15, then opened the gaps: narrower signal tracks (0.153, +5V 0.163), some vias at 0.45/0.2, a few tracks and vias moved by hundredths of a mm, two small pour-only keepouts (`jlc_2oz_gap_*`).
- Next time: before routing a 2 oz board, check that the `.kicad_dru` has an outer clearance floor.
- Left: 6 more creepage findings in verify than before. The waivers match by position, and the findings moved. The gaps are wider than before.

## 2026-12-25 [P7][fab][cpl] The CPL turned two LEDs backwards because their pads had no pin names
- `cpl_verify.board_roles` reads anode and cathode from the pad pin names. D601 and D602 had none, and their part numbers' model package did not match the footprint name, so it guessed pad 1 = cathode. On these LEDs pad 1 is the anode (schematic pin 1 = A). CPL.csv had both turned 180°.
- The only signs were warnings: three `cpl_silk_mark` findings in dfm. D603 was right.
- Fixed (ac80e): pin names A and K on pads 1 and 2 of D601, D602, D603 on the board; fab files exported again.
- The names are set on the board only. I have not checked that regenerating or updating the board keeps them. After that, look at D601 to D603 in CPL.csv again.
- Next time: a `cpl_silk_mark` or assumed-polarity finding on a diode or LED means check it against the schematic before ordering.

- 2026-12-25 (ac80e): `board_update.py` on a copy of the board keeps the D601-D603 pin names A/K. A full rebuild from `kicad/gen/` was not tried, and CPL.csv was not exported again.
- 2026-12-25 (ac80e): courtyards were redrawn at 0.05 mm past the pads; no part moved. The gerbers, CPL and BOM in `fab/` are older than the board now. C404/Q401 and C412/Q405 pads are 0.10 mm apart on the same net (VM): inspect those joints on the first board (waived in reports/place-waivers.json, not owner-approved).

## 2026-12-26 [P7][power] Two signal traces cut the phase A and phase C pours, and the gates before verify did not say so
- `check_irdrop` found the necks. The traces moved, and the hottest listed neck now rises 1.4 °C.
- The clean-up pass (`route_cleanup.py`, dejog) first opened a 0.091 mm sliver of GND against GND, under JLC's gap for 2 oz. Same-net slivers are not caught by its rollback. Next time: run dfm again after every clean-up pass.

## 2026-12-26 [P3][regulator] R202 was worked out wrong: the +5 V rail was 5.18 V
- 33.2k over 10k at the LM5164's 1.2 V reference (https://www.ti.com/lit/ds/symlink/lm5164.pdf) is 5.18 V. `a797a` found it. R202 is now 31.6k (C25967, the same part as R201), which is 4.99 V.
- No gate compared the divider with the rail's name. Next time: work out each feedback divider from the datasheet's reference before layout.
- Left as it is: C210 (2.2 nF) is under the datasheet's guide value of about 3.2 nF for this divider and frequency. The +5 V ripple step in `bringup/procedure.md` covers it. It has not been measured.

## 2026-12-26 [P9][stock] Two parts were short at JLC
- C2918502 (the 10 uF 50 V capacitors) is now C432929.
- JLC had no LM74500-Q1, so U101 is fitted by hand (`assembly: hand_install` in parts.json). Without it Q101 stays off.

## 2026-12-26 [P9][fab] What the order files need when they are rebuilt
- Run `bom_cpl.py` with `--parts parts/parts.json`. Without it the MPN column and prebuy.csv come out empty, with no error.
- CPL.csv still had C201's old position until it was exported again. Export it after every placement change.
- U202 and U203 have no pin-1 mark in the silkscreen, so JLC may email to ask. Add one in the next revision.
- The board file names no 3D models, so a KiCad render shows bare pads. The guide's picture came from a copy with models filled in.
- `fab/` now matches the board. The notes above that say it is older, or that count creepage findings left in verify, are out of date.
- `bringup/procedure.md` is still September's. It has no step for the temperature sensor.

## 2026-12-26 [P9][order] One capacitor on the bottom doubles the assembly price
- C408 (100 nF, 1210) is the only part on the bottom. JLC's Economic assembly fits one side only, so the order has to use Standard on both sides. By JLC's price page that is about US$188 for five boards, where order_quote.py said US$101.
- Fixed the same day: order_quote.py now sees parts on both sides, and counts the parts too. `fab/quote.json` was made again with it.
- C606 (C57112) was on the board but not in `parts/parts.json`, and two lines had no price, so the parts total left all three out. They are in now.
- The board has no edge rails or fiducials, and JLC lists both as needed for Standard. Next time: keep every part on one side, or draw the rails and fiducials.

## 2026-12-26 [P8][clearance] The copper pours were older than the rules
- KiCad's check passed on the pours as saved. Filled again, it gave 41 errors, all on the `Pwr_4p2566mm` class: 0.15 mm where the class asks for 0.2 mm. About 16 ground vias and 10 tracks moved by up to 0.3 mm, and the ground via by RT501 by 0.65 mm. Ten of the 41 were at one spot, J601 (next line). Now 0 errors both ways. Next time: refill before the check, and again before the export.
- One spot stays closer, NRST at the debug header J601. The reason is in `requirements.md`, "GND clearance".
- A via moved for clearance can land inside a pad. RT501's did, and `VIA-FILL.md` showed it as `NO`. Read that column after every move.
- Waivers match by position, so nine of them stopped matching when their copper moved by under 1 mm. They point to the new positions now. One more was for a spot that is gone and now covers a new one, and one was added. None has the owner's approval as a release waiver.
- Done 2026-12-27, see the next section: the snubber nets (SNB_*), the high-side gates (GATE_H*), Q_GATE and VCAP were not in the `voltages` list in `constraints.json`, so no rule held them to 0.4 or 0.5 mm.

## 2026-12-27 [P8][clearance] The snubber, gate, Q_GATE and VCAP nets now have the wide gaps
- With the 11 nets in `voltages`, KiCad gave 46 errors in 22 net pairs. Now it gives 0. Only gaps to a pad count; track to track stays at 0.15 mm, like the other high-voltage nets.
- Six parts moved, and none of them is fitted: R432, R434, R435, R436, C432 and C435. R435 was about 45 mm from C435, so that snubber would hardly have worked. Next time: place each snubber R beside its C before routing.
- Q_GATE and VCAP are entered at 57 V, the same as the boot and gate nets. That is a guess on the safe side: `requirements.md` gives no figure for them.
- No new exceptions. Six old ones point to new positions because their copper moved. The owner has not approved them as release waivers.
- Run the place and drc_routed gates on the scratch copy too, before the board is put back. KiCad's check alone missed what they found.
- `bom_cpl.py` overwrites the priced BOM files. If Digi-Key answers 429, take the priced files back from git.
- The guide builds with lualatex, run three times in `reports/guide/`, with `TEXINPUTS=.:/opt/pdf-material-builder/references/house-style:`. The fallback style in pcb-flow looks different. Figure 1 is still the picture from before the move.

## 2026-12-27 [P8][current] The phase nets now say where the motor current enters and leaves
- `check_current` held the thinnest strip of each phase pour to the full 10 A, side strips to unfitted snubber parts included. pcb-flow #2428 joined the pours, the thinnest strip became another one, and PHASE_B failed at a strip that only feeds R434 and C433.
- Each PHASE entry in `constraints.json` now has `source_ref` (its test pad) and `sinks` (its high-side FET). The check then solves the net and holds each strip to its own current. The low-side FETs pass too, tried on a copy.
- PHASE_B's fullest strip carries 3.6 A of 4.46 A. PHASE_A has one short 1.52 mm strip at (45.18, 72.50) on B.Cu with 10 A, where a long one could carry 6 A. The solve gives it no extra heat. Measure it at bring-up, and widen it if the board is revised.
- Nine phase exceptions matched nothing after that and are gone. Next time: give `source_ref` and `sinks` with the first current entry, before anyone writes an exception.
