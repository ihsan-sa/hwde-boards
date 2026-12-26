"""lumina-flash PULSE sheet (B7): RUN idle hold Q22 + D70/D71 on FB, U20 OPA2171
two-channel linear current sink (Q20/Q21 IRFP260N, R20/R21 20 mOhm),
J3 LED/NTC connector. Build: kicad/gen/root.py."""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve()
BOARD = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))
import _libs  # noqa: E402

_libs.register(BOARD)
import schlib  # noqa: E402
from _libs import Grid, part, ic, dec, testpoint, K_A  # noqa: E402

R = "0603WAF{}T5E"
NFET = {"1": "G", "2": "S", "3": "D"}


def channel(sh, g, n, k):
    """One V-to-I sink: k = 1 (A) or 2 (B)."""
    gate_o, gate, src, fb, drn = (f"GATE{k}_O", f"GATE{k}", f"SRC{k}",
                                  f"FB{k}", f"LED_K{k}")
    # P11 (N2/M3): complementary emitter follower between U20 and the gate network.
    # The 680 pF comp loop leaned on U20's output resistance (OPA2171 Zo ~150 R typ,
    # 300 R corner) x the gate load to roll off HF gain; with the drain snubber that
    # failed PM at Ro 300. The buffer takes Ro out of the loop; RX sets the GM.
    # Retune 2026-12-25: the loop was unstable with a real IRFP260N (gfs >= 27 S);
    # benches now run kp 13 (datasheet min) and 28 (typical). RX 47 R, R26/27 1k,
    # C73/74 820p, R72/73 3.3k, R74/75 33k. reports/led-loop-2026-12-25/.
    oa, eb = f"OA{k}", f"BUF{k}_E"
    qn, qp = (27, 28) if k == 1 else (29, 30)
    part(sh, g, "MMBT3904-C20526", f"Q{qn}", f"MMBT3904 (gate buffer {k} hi)",
         {"1": oa, "2": eb, "3": "+12V"}, expect={"1": "B", "2": "E", "3": "C"})
    part(sh, g, "MMBT3906_C2143", f"Q{qp}", f"MMBT3906 (gate buffer {k} lo)",
         {"1": oa, "2": eb, "3": "GND"}, expect={"1": "B", "2": "E", "3": "C"})
    part(sh, g, R.format("470J"), f"R{115 + k - 1}", f"47R (buffer out {k})",
         {"1": eb, "2": gate_o})
    part(sh, g, R.format("2201"), f"R{117 + k - 1}", f"2.2k (buffer bias {k})",
         {"1": eb, "2": "GND"})
    part(sh, g, R.format("220J"), f"R{22 + k - 1}", f"22R (gate stop {k})",
         {"1": gate_o, "2": gate})
    part(sh, g, R.format("1002"), f"R{24 + k - 1}", f"10k (gate pull-down {k})",
         {"1": gate, "2": "GND"})
    part(sh, g, "IRFP260NPBF", f"Q{20 + k - 1}", "IRFP260N (heatsink)",
         {"1": gate, "2": drn, "3": src},
         expect={"1": "G", "2": "D", "3": "S"})
    part(sh, g, "RLP25FEGR020", f"R{20 + k - 1}", "20m 1% 2512 Kelvin",
         {"1": src, "2": "GND"})
    part(sh, g, R.format("1001"), f"R{26 + k - 1}", f"1k (FB {k})",
         {"1": src, "2": fb})
    # 1.2 nF C0G pair; values set by kicad/sims/u20_loop_*.cir and pulse_edge.cir
    part(sh, g, "CC0603JRNPO9BN122", f"C{71 + k - 1}", f"1.2nF C0G (comp {k}a)",
         {"1": gate_o, "2": f"COMP{k}_M"})
    part(sh, g, "CC0603JRNPO9BN122", f"C{75 + k - 1}", f"1.2nF C0G (comp {k}b)",
         {"1": f"COMP{k}_M", "2": fb})
    g.newrow()
    # 2M: ~2.5 mV zero offset, above the OPA2171 Vos max of 1.8 mV
    part(sh, g, R.format("2004"), f"R{28 + k - 1}", f"2M (zero-ref offset {k})",
         {"1": "+5V", "2": fb})
    # idle hold: CLAMP_G high (RUN low) lifts FB ~0.3 V above REF_G
    part(sh, g, "1N4148WST4", f"D{70 + k - 1}", f"1N4148W (idle FB hold {k})",
         {"1": f"HOLD{k}_K", "2": "CLAMP_G"}, expect=K_A)
    part(sh, g, R.format("3301"), f"R{72 + k - 1}", f"3.3k (idle FB hold {k})",
         {"1": f"HOLD{k}_K", "2": fb})
    # edge kick: CLAMP_G step pushes charge into the integrator
    part(sh, g, R.format("3302"), f"R{74 + k - 1}", f"33k (edge kick {k})",
         {"1": "CLAMP_G", "2": f"KICK{k}"})
    # 820 pF behind 33k: trades 10 % rise time (~82 us) against turn-on overshoot
    part(sh, g, "CC0603JRNPO9BN821", f"C{73 + k - 1}", f"820pF C0G (edge kick {k})",
         {"1": f"KICK{k}", "2": fb})
    # P11 (N2/M3): drain snubber LED_Kk -> BANK, damps the harness L against the
    # FET Coss/LED string; 1 uF 50 V 1206 X7R (0.5-1.1 uF over bias/tol) + 3.3 R, tight
    # at Qk's drain. 4.7 uF made the 10 % rise 148 us (> 100 us); with the buffer,
    # 1 uF keeps PM >= 45 at every harness L / op-amp Ro corner (sims/u20_loop_*);
    # 3.3 R (was 1 R) damps the snubber's discharge into SRC: LED peak 129 -> 100 %
    # ch1: drain-R-C-BANK; ch2: drain-C-R-BANK (same series RC, order set by Q21's
    # layout so the C pad merges into the LED_K2 pour and R77 sits off the pour)
    if k == 1:
        rn, cn = {"1": drn, "2": f"SNUB{k}"}, {"1": f"SNUB{k}", "2": "BANK"}
    else:
        cn, rn = {"1": drn, "2": f"SNUB{k}"}, {"1": f"SNUB{k}", "2": "BANK"}
    part(sh, g, "CRCW08053R30FKEAHP", f"R{76 + k - 1}", f"3.3R (drain snubber {k})", rn)
    part(sh, g, "CC1206KKX7R9BB105", f"C{78 + k - 1}", f"1uF 50V (drain snubber {k})", cn)


def build() -> schlib.Sheet:
    sh = schlib.Sheet("pulse",
                      title="lumina-flash: 2 x 7 A linear pulse sink, J3 LED",
                      paper="auto", date="2026-12-10", company="ai-ee",
                      pwr_base=400)
    g = Grid()

    # ---- reference + idle hold (REF_G is never loaded) ---------------------------------------------------
    part(sh, g, R.format("1001"), "R70", "1k (REF_G series)",
         {"1": "PWM_REF", "2": "REF_G"})
    # P10: REF_G filter at U20's + inputs; its GND pad Kelvins to the shunt ground (R21.2)
    # P11 (N1): 10 nF (R70 1k -> tau 10 us) so REF_G settles inside STROBE_SETTLE_US 400 us
    part(sh, g, "0603B103K500NT", "C77", "10nF (REF_G filter)",
         {"1": "REF_G", "2": "GND"})
    part(sh, g, R.format("5601"), "R71", "5.6k (idle hold pull-up)",
         {"1": "+12V", "2": "CLAMP_G"})
    part(sh, g, "2N7002", "Q22", "2N7002 (RUN invert)",
         {"1": "RUN", "2": "GND", "3": "CLAMP_G"}, expect=NFET)
    ic(sh, g, "OPA2171AIDR", "U20", "OPA2171AIDR",
       {"3": "REF_G", "2": "FB1", "1": "OA1",
        "5": "REF_G", "6": "FB2", "7": "OA2",
        "8": "+12V", "4": "GND"},
       expect={"1": "OUTA", "2": "INA-", "3": "INA+", "4": "V-",
               "5": "INB+", "6": "INB-", "7": "OUTB", "8": "V+"},
       decoupling=[dec("C70", "8", "+12V")])
    g.newrow()
    channel(sh, g, "A", 1)
    channel(sh, g, "B", 2)
    g.newrow()

    # ---- J3 LED string + emitter NTC --------------------------------------
    part(sh, g, "39301100", "J3", "Mini-Fit Jr 2x5 (LED/NTC)",
         {"1": "BANK", "2": "BANK", "3": "BANK", "4": "BANK", "5": "NTC_E",
          "6": "LED_K1", "7": "LED_K1", "8": "LED_K2", "9": "LED_K2",
          "10": "GND"})
    testpoint(sh, g, "TP30", "REF_G")
    testpoint(sh, g, "TP31", "SRC1", "ISNS1 (LED current A)")
    testpoint(sh, g, "TP32", "SRC2", "ISNS2 (LED current B)")
    testpoint(sh, g, "TP33", "GATE1")
    testpoint(sh, g, "TP34", "LED_K1", "LED- A (drain)")
    testpoint(sh, g, "TP35", "LED_K2", "LED- B (drain)")
    g.newrow()
    _libs.hier(sh, g, ["PWM_REF", "RUN", "NTC_E"])
    _libs.rails(sh, g, [("BANK", "power:VCC", False),
                        ("+12V", "power:+12V", False),
                        ("+5V", "power:+5V", False),
                        ("GND", "power:GND", False)])
    _libs.note(sh, g, "J3 LED connector (Molex 39301100):\n"
               "1-4 LED+ (BANK), 5 emitter NTC (other end to pin 10),\n"
               "6-7 LED- channel A (Q20), 8-9 LED- channel B (Q21), 10 GND.\n"
               "Pin 1 position per Molex drawing (to confirm at layout).\n"
               "REF_G 0-137.6 mV -> 0-6.88 A per channel (20 mOhm).\n"
               "RUN low: Q22 off, CLAMP_G high, FB held ~0.3 V above REF_G\n"
               "through D70/D71, gates off. Rise/fall < 100 us: kicad/sims/pulse_edge.cir.\n"
               "J3 pins 1-4 BANK unfused: see decisions (harness/insulation).")
    return sh


if __name__ == "__main__":
    sys.exit(_libs.run("pulse_sheet", build, sys.argv[1:]))
