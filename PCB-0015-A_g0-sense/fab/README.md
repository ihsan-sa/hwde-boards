# g0-sense - FAB PACKAGE (P9/P10)

USB-C powered temperature/humidity sensor node. 2-layer, **35.790 x 28.340 mm**,
1.6 mm FR-4, HASL, green. Exported 2026-12-27 from
`kicad/PCB-0015-A_g0-sense.kicad_pcb`
(`sexpr_no_uuid:0a472129f23bfa2418c776265e5cf87591cda2081ebd9aa46eb75cc655765252`).

**Don't order yet: see `DO-NOT-ORDER.md`.**

Gates on this board: `erc`, `place`, `drc_routed` and `dfm` pass. `dfm` has 4
warnings (section 7). `verify` **fails with 10 findings** and has 36 warnings:
`reports/gate-verify.json`. What each one is:
`../../PCB-0007-0015-TRIAGE-2026-12-27.md`.

`attestation.json` was signed on 2026-08-27 for an older board and an older
CPL.csv. It doesn't cover these files.

---

# 1. ORDER SETTINGS

| Field | Value |
|---|---|
| Layers | 2 |
| Size | 35.79 x 28.34 mm |
| Thickness | 1.6 mm |
| Surface finish | HASL (with lead) |
| Solder mask | Green |
| Copper weight | 1 oz outer |
| Quantity | 5 (prototype) |
| Assembly | JLC **Economy** PCBA, top side only, 24 of 26 parts |

**Estimated** cost at qty 5: **USD 42.68 total, 8.54/unit** (PCB 2.00 +
assembly 40.68: setup 8.00, feeders 24.00 for 8 Extended parts, stencil 8.00,
joints 0.68 over 80 joints). Source: `fab/quote.json`, `estimated: true` -
these are transcribed headline prices with no panelization and no promotions.
**The JLC cart is the only real quote.** Confirm before paying.

---

# 2. !!! SENSIRION ASSEMBLY RULES - THESE ARE NOT OPTIONAL !!!

U3 is a Sensirion SHT40. Sensirion **FORBIDS board wash**. Put these in the JLC
order remarks verbatim; a washed board is a scrapped board:

- **NO post-assembly board wash / no aqueous cleaning.**
- **No-clean solder paste only.**
- **No vapor-phase reflow.**
- **No hand rework on U3.**

# 3. !!! PANELIZATION - ONE REMARK THAT CANNOT BE FIXED LATER !!!

The right-hand edge (x = 54.75, y 38.05-44.95) is the free end of the **SHT40
thermal isolation tongue** - a cantilever formed by two 5.5 mm Edge.Cuts slots,
carrying the sensor. **Ask JLC NOT to land break-off tabs or mouse-bites on that
edge.** A tab there puts depanelization stress straight into the tongue root and
leaves a rough breakout beside the sensor aperture. Costs nothing to request;
unrecoverable if it happens.

---

# 4. POLARITY / ROTATION - WHAT WAS CHECKED AND WHAT YOU STILL CHECK

`dfm_check` ran with the schematic as the polarity oracle: **26 refs checked,
zero `cpl_polarity` findings, no `rotation_delta_deg` on any part.** The CPL
angles for the polarized parts:

| Ref | Part | CPL rotation |
|---|---|---|
| C3 | 22 uF tantalum, CASE-A | 0 |
| D1 | SMF5.0A TVS, SOD-123 | 0 |
| D2 | Red LED (power) | 180 |
| D10 | Green LED (user) | 180 |
| U3 | SHT40, DFN-4 | 90 |
| J1 | USB-C receptacle | 270 |
| U1 | AMS1117-3.3, SOT-223 | 180 |
| U2 | STM32G030F6P6, TSSOP-20 | 270 |

**Changed 2026-12-25:** U1, U2 and U3 were wrong in CPL.csv until then, so the
`dfm_check` result above had missed them. The table shows the corrected angles,
checked against each part's LCSC footprint model. `attestation.json` was made
for the old CPL.csv and no longer matches it.

That proves the CPL agrees with the schematic for every part. It does **not**
replace your own check: at upload, **eyeball JLC's rendered part preview** for
C3, D1, D2, D10 and U3. A reversed tantalum or TVS is a dead board.

**U3's silkscreen**: the outline and pin-1 dot are drawn with 0.15 mm lines
since 2026-12-27, JLC's minimum, so they should print. U3's orientation still
comes from the CPL rotation above.

---

# 5. HAND-INSTALL PARTS (not in BOM.csv / CPL.csv)

J3 and J4 are **DNP 0.1 in THT headers** - JLC does not fit them; they appear in
`BOM-full.csv` only, marked, with an `Instructions` column. Solder them yourself.

**The board silk could not fit all eight pin labels** (1.34 mm of available gap
against a 1.70 mm minimum label at this pitch), so only pin 1 and pin 4 are
marked on each header. **Here is the full pinout - pin 1 is the left-hand pad
looking at the top of the board with the USB-C connector on your left:**

| | Pin 1 | Pin 2 | Pin 3 | Pin 4 |
|---|---|---|---|---|
| **J3 (SWD)** | GND (marked "G") | +3V3 | SWDIO | SWCLK (marked "CLK") |
| **J4 (UART)** | GND (marked "G") | +3V3 | UART_TX | UART_RX (marked "RX") |

UART_TX is the **MCU's** transmit pin - cross it to your adapter's RX.

R1, R2 and C10 have their labels under J1's shell and U2 once the board is
assembled. Use the schematic PDF to find them.

---

# 6. HUMAN STEPS (H5 - payment is never automated)

1. Upload `fab/PCB-0015-A_g0-sense_gerbers.zip` to https://jlcdfm.com/ and read the DFM
   report (JLC's own 30+ checks; no public API, so this step is manual).
2. Upload the same zip at https://cart.jlcpcb.com/quote; confirm the real price
   against the estimate in section 1.
3. For assembly: upload `fab/BOM.csv` and `fab/CPL.csv`, then check the rendered
   part preview for every polarized part (section 4).
4. Paste the section 2 and section 3 remarks into the order notes.
5. On the quote page pick **via fill (epoxy filled, capped)**. Eight vias sit
   inside solder pads (`VIA-FILL.md`), and open vias drain the solder away.
   This adds to the estimate in section 1.
6. Review, then pay.

---

# 7. WHAT THE CHECKS STILL REPORT

- **`check_thermal` on U1 fails again.** The approval in
  `reports/verify-waivers.json` was for the August board, so it doesn't apply
  to this one. The owner has to approve it again. The evidence hasn't changed: the checker's theta_JA model
  credits only same-net top copper and ignores the 810.9 mm2 B.Cu GND spreader
  under the regulator. Against the vendor tables for this package (AMS1117 p5
  Table 1: 80 C/W; TI LM1117 Table 9-2: 84 C/W) the rise is 40.8-42.8 C, inside
  the declared 45 C budget - Tj 82.8 C at the governing 0.51 W case, 109.7 C at
  the entitlement-abuse case, against a 125 C limit. Full evidence and the
  proof that no geometry on this outline can satisfy the model:
  `reports/verify-waivers.json`.
- **1 `pdn_no_bulk` warning on VBUS** - correct by design: bulk ahead of the PTC
  is forbidden by the USB-C 10 uF attach limit, so the 10 uF sits one PTC
  downstream on +5V.
- **4 `dfm` warnings**: J1's four plated slots are 1.2 x 0.8 mm and JLC prefers
  a length of at least twice the width; C1 and D2 have uneven copper on their
  two ends and could stand up in the oven; one sharp notch in the F.Cu copper.
- The other `verify` findings are in the triage file named at the top.
- **Bring-up check**: verify RH readings under sustained load. The LDO-to-sensor
  heat bias with a 300 mA Qwiic draw is not knowable from geometry.
