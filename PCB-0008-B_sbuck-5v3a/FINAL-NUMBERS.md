# sbuck-5v3a - answers to the brief's "BEFORE DECLARING DONE" checklist

Synchronous buck: 7-18 V DC in (12 V nom) -> 5.0 V +/-2% at 3 A. 50 x 40 mm, 4 layer.

**2026-12-27:** C2, C3, C14, J1 and J2 changed. Sections 1, 3 and 4, the output ripple in section 2 and the limits at
the end were written again for that. The other sums in section 2 are from August, and none of the five parts is in them.

---

## 1. DRC and ERC clean, zero unrouted nets

| Gate | Result |
|---|---|
| `erc` | **PASS** - 0 errors, 0 warnings |
| `sim_due` | **PASS** - 0 findings |
| `sim` (`kicad/sims/`) | **PASS** - 0 errors, 0 warnings. The load step runs at 12 V in; limit 1 below covers 7 V |
| `place` | **PASS** - 0 violations |
| `drc_routed` | **PASS** - 0 errors, 0 warnings, **0 unrouted** |
| `verify` | **PASS** - 0 failing, 30 warnings, 5 notes |
| `dfm` (on exported gerbers) | **PASS** - 0 failing, 6 warnings, 2 notes |

The warnings are listed in `reports/gate-*.json`. Two waivers from August are still in
`reports/verify-waivers.json`, both for `check_pdn`. Nothing matches them any more, so they hide nothing.

## 2. Recomputed from the parts actually chosen

### Inductor peak current - L1 = FAUL1050-6R8MT, 6.8 uH, 500 kHz
dI = (Vin - Vout) * D / (L * fsw), D = Vout/Vin. Worst at the HIGHEST input:

| Vin | D | dI | dI as % of Iout | Ipk = 3.0 + dI/2 |
|---|---|---|---|---|
| 7 V | 0.7143 | 0.420 A | 14.0% | 3.210 A |
| 12 V | 0.4167 | 0.858 A | 28.6% | 3.429 A |
| **18 V** | **0.2778** | **1.062 A** | **35.4%** | **3.531 A** |

**Ipk = 3.531 A at Vin = 18 V.** Ripple lands at 35.4% at the high line, inside the
brief's 20-40% target band. L1's Isat was qualified at 50 C AMBIENT, not 25 C - every
ferrite-wound candidate failed that test and was rejected on it.

### Input capacitor RMS current
Icin_rms = Iout * sqrt(D * (1-D)), maximised at D = 0.5:

| Vin | D | Icin_rms |
|---|---|---|
| 7 V | 0.7143 | 1.355 A |
| **10 V** | **0.5000** | **1.500 A** |
| 12 V | 0.4167 | 1.479 A |
| 18 V | 0.2778 | 1.344 A |

**Worst = 1.500 A at Vin = 10 V - INSIDE the operating range, not at the 12 V nominal
point.** Shared across 4x 4.7 uF/50 V X7R 1206 (C29823) plus the 100 nF close-in cap.

### Output ripple - dV = dI/(8 * fsw * Cout) + dI * ESR

At 18 V in, where dI is 1.062 A. Cout is the four ceramics, C10 to C13:

| Cout (effective) | capacitive | ESR (2 mOhm) | total pk-pk |
|---|---|---|---|
| 50.2 uF (low corner, hot and aged) | 5.29 mV | 2.12 mV | **7.41 mV** |
| 62.3 uF (geo mean) | 4.26 mV | 2.12 mV | **6.39 mV** |
| 77.4 uF (high corner) | 3.43 mV | 2.12 mV | **5.55 mV** |

**7.4 mV pk-pk at most against a 50 mV limit.** C14, the 220 uF polymer, isn't counted. It takes a
share of the ripple current, so the real ripple is a little lower. Cout is quoted as a BAND, not a
point, because no vendor DC-bias curve exists for any MLCC on this board (see "honest limits" below).

### Junction temperature at 50 C ambient, natural convection
**Tj ~ 98.7 C, margin 6.3 C** against a 105 C design limit (125 C spec floor minus
20 C). Model band at the tool's own +/-30%: **87.5 - 108.4 C**. AP64350 abs max is 150 C.

Two models disagree and the difference matters:
- `check_thermal` reports 54.17 C rise vs 55 allowed - "0.83 C of headroom". **This is
  not a property of this layout.** a_eff measures 2137 mm^2 and clamps to A_SAT 645, so
  theta is a constant for any 4-layer board above 645 mm^2; the 12 vias and three
  ground planes move it by 0.00 C.
- The P1/P2 board-level ladder (h_conv 7.41, h_rad 8.08, R_ba 19.0 C/W, independently
  reproduced to ~2% by the reviewer) is the believable one, corrected for 12 vias
  rather than 16 (2.16 -> 2.88 K/W, +0.76 C).

**The dominant thermal lever is MOUNTING, not layout: 53% of cooling is radiation from
two faces.** An enclosure that blocks one face invalidates this number.

Efficiency at 12 V / 3 A: **90.1% modelled** (1.646 W loss of the 2.045 W allowed by
the >88% floor).

## 3. LCSC stock - all 25 distinct parts have a JLC part number

`bom_complete: true`, zero missing LCSC codes. Full table in `parts/parts.json` and
`fab/BOM.csv`. These ten were read again on 2026-12-27:

| Ref | Part | LCSC | Tier | Stock |
|---|---|---|---|---|
| **L1** | **FAUL1050-6R8MT** | **C5298292** | Extended | **152** |
| U1 | AP64350SP-13 | C2071691 | Extended | 5,840 |
| Q1 | AO4407A | C16072 | Extended | 28,230 |
| F1 | 0685T5000-01 | C3163312 | Extended | 4,654 |
| J1/J2 | DB128L-5.08-2P-GN-S | C395868 | Extended | 25,695 |
| C10-C13 | TCC1210X7R226K250MT | C49118556 | Extended | 41,179 |
| C14 | T520B227M006ATE035 | C212685 | Extended | 12,248 |
| R5 | 0603WAF7502T5E | C23242 | Basic | 497,922 |
| C2 | 0603B222K500NT | C1604 | Basic | 691,913 |
| C3 | CC0603JRNPO9BN100 | C106245 | Extended | 1,229,031 |

**L1 is the thinnest line on the board, 152 pcs now and 763 in August, and it has no true second
source** - no non-cjiang part meets 6.8 uH / <=25 mOhm-hot / stock together. Check it again before
you order. U1 also has no pin-compatible alternate (AP64350 and LMR33630 differ on 4 of 8 pins).
C14 has one: Panasonic's 6TPE220MAZB, C79111, 53,013 in stock. It is 220 uF, 6.3 V and 35 mOhm in the same case, and it
is rated to 105 C, where the KEMET is rated to 125 C.

## 4. The four geometry numbers

| Deliverable | Measured | Requirement |
|---|---|---|
| **Input loop enclosed area** | **2.57 mm^2**, and **ZERO vias inside it** | minimise |
| **Switch node copper** | **30.44 mm^2**, F.Cu only (0.000 on In1/In2/B.Cu), >=3.0 mm wide, 5.65 mm from the nearest edge, 15.4 mm from J2's pads | <=40 mm^2 ceiling, >=2.5 mm floor |
| **Feedback trace** | **2.03 mm** from C12's +5V pad to the tap; 2.95 mm R6->U1 pin 5; 14.6 mm of track in all; **3.45 mm from L1's pads**, 2.94 mm from /SW | short, away from SW/L1, tapped at the OUTPUT CAP |
| **Thermal vias** | **12** in U1's exposed pad (3x4 at 0.90 mm, hole-gap 0.600 vs JLC's 0.500 floor) **+ 6 ring vias** | 12 (16 is geometrically impossible - see below) |

FB senses at the output capacitor terminal, not the inductor pin, so it regulates the
right node. C9 (100 nF) sits 0.7 mm off U1's VIN pad with its return through a 0.67 mm
inter-pad slot - no vias in the loop.

**16 thermal vias cannot fit.** The exposed pad is 3.502 x 2.613 mm; four 0.55 mm lands
at 1.0 mm pitch need 3.55 mm, and JLC's 0.5 mm hole-to-hole floor caps the array at
3 x 4 = 12. Cost is +0.5 C. The 16 figure was our own derivation - the datasheet says
only "add as many vias as possible".

### IR drop measured on the real copper

| Net | Current | Resistance | Worst drop | jmax |
|---|---|---|---|---|
| +VIN | 2.60 A | 5.36 mOhm | 14.0 mV | 2.65 A/mm |
| +5V | 3.30 A | 2.65 mOhm | **8.7 mV** (0.17% of 5 V) | 2.55 A/mm |
| GND | 3.30 A | **0.40 mOhm** | **1.3 mV** | 0.46 A/mm |

Measured again on 2026-12-27: `reports/p8_irdrop.json`. GND's number still moves 14% when the grid is made
finer, so read it as about 0.4 mOhm.

---

## Honest limits - what is NOT proven

1. **The load step is under 200 mV at 12 V in, and it can go past that at 7 V in.** This is simulated. At 12 V
   in, where the 200 mV is asked, 0 to 3 A dips the output 87 to 99 mV on the chips in the datasheet's pictures.
   On a chip with the datasheet's printed numbers it dips 157 mV, and 174 mV with every part at its worst value.
   At 7 V in the printed chip dips 402 mV, and 430 mV at worst. It is under 200 mV from 11 V up. The other chips
   dip 158 mV at most at 7 V. The printed chip can also take 115 us to come back inside 2%, 15 us over the
   100 us. After 3 A to 0 A it goes up to 5.148 V and takes up to 10 ms to come back. The sums are in
   `kicad/gen/root.py`, section 2.9.
2. **Nobody has measured the loop on a board.** The simulated phase margin is 48 deg or more on both kinds of
   chip, with every part at its worst value. The August values left 15 to 36 deg. Measure it with a network
   analyser. R5, C2 and C3 are 0603 parts and can be changed with an iron. **Bench item #1.**
3. **No vendor DC-bias curve exists for ANY MLCC on this board.** Every effective-
   capacitance figure is a conventional-industry estimate. This is the dominant
   uncertainty and it propagates into every loop number above.
4. **Q1's dv/dt immunity and body-diode single-pulse rating cannot be bounded** - the
   AO4407A datasheet publishes no Ciss/Crss/Coss and no body-diode pulse curve.
5. **Hot-plug inrush peak is not closed from published data.** Screw terminals are a
   wire-then-power connector, and C4's 80 mOhm ESR is a stated damping requirement.
6. **Three part names print nearer to another part than to their own:** C1's is nearer C5, C9's nearer U1 and
   D1's nearer H4. Ten more are as near to a neighbour as to their own part. "VIN 7-18V", "VOUT 5V 3A", the
   + and - and the TP1-TP7 names are right.
7. **The front pours sit about 0.102 mm from other copper in many places, and JLC's floor is 0.1016 mm.** The smallest
   gap is 0.1019 mm, between +5V and GND beside C12. After any change to the pours, run `drc_routed` and `dfm` again.
8. **The model of U1 is ours.** `kicad/sims/` runs the loop and every switching cycle of the load step with a model
   we fitted to the datasheet. We found no maker's model for U1. The ringing on /SW isn't in it.
9. **C14 has limits the ceramics don't.** It has a + side. It is rated 6.3 V, and KEMET allows 5.67 V up to 105 C.
   The output is 5.0 V, and U1 stops switching at 5.5 V. A load that jumps between 0 and 3 A 20,000 times a second
   puts 1.18 A in it. KEMET allows 1.33 A up to 85 C and 0.475 A at 105 C, so keep the board under 85 C with such a load.
10. **JLCDFM and payment are human steps** - this package is order-READY, not ordered.
