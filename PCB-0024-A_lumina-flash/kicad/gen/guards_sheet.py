"""lumina-flash GUARDS sheet (B8): U21A pulse one-shot (Rext option R80/
R81/R82), U21B DIN watchdog, U22 3 Hz hold-off + JP1, U24A 23 ms hard cap,
U24B/C window ANDs, U24D bank regulation, U23 NTC hot/open, RUN wire-AND.
Build: kicad/gen/root.py."""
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


def build() -> schlib.Sheet:
    sh = schlib.Sheet("guards",
                      title="lumina-flash: one-shots, hard cap, NTC and RUN gating",
                      paper="auto", date="2026-12-10", company="ai-ee",
                      pwr_base=500)
    g = Grid()

    # ---- U21 74HC123: A pulse one-shot, B DIN watchdog -------------------
    ic(sh, g, "74HC123D,653", "U21", "74HC123D",
       {"1": "HOLD", "2": "FIRE", "3": "+5V", "4": "NQ1", "13": "PULSE",
        "14": "CX1", "15": "RCX1",
        "9": "GND", "10": "DIN_BUF", "11": "+5V", "5": "NC", "12": "NQ2",
        "6": "CX2", "7": "RCX2", "16": "+5V", "8": "GND"},
       decoupling=[dec("C84", "16", "+5V")])
    part(sh, g, "1206N104J500", "C80", "100nF C0G 1206 (pulse Cext)",
         {"1": "RCX1", "2": "CX1"})
    part(sh, g, R.format("2203"), "R80", "220k (10 ms, default)",
         {"1": "+5V", "2": "RCX1"})
    g.newrow()
    part(sh, g, R.format("2202"), "R81", "22k (1 ms option) DNP",
         {"1": "+5V", "2": "RCX1"})
    part(sh, g, R.format("4303"), "R82", "430k (20 ms option) DNP",
         {"1": "+5V", "2": "RCX1"})
    part(sh, g, "CL31B105KCHNNNE", "C81", "1uF X7R 100V 1206 (watchdog Cext)",
         {"1": "RCX2", "2": "CX2"})
    part(sh, g, R.format("1473"), "R83", "147k (66 ms watchdog, <= 93 ms)",
         {"1": "+5V", "2": "RCX2"})
    g.newrow()

    # ---- U22 3 Hz hold-off + JP1 -------------------------------------------
    ic(sh, g, "74LVC1G123DP,125", "U22", "74LVC1G123 (3 Hz hold-off)",
       {"1": "GND", "2": "PULSE", "3": "+5V", "4": "GND", "5": "HOLD_Q",
        "6": "CX3", "7": "RCX3", "8": "+5V"},
       decoupling=[dec("C85", "8", "+5V")])
    part(sh, g, "CL31B105KCHNNNE", "C82", "1uF X7R 100V 1206 (hold-off Cext)",
         {"1": "RCX3", "2": "CX3"})
    part(sh, g, R.format("4303"), "R84", "430k (hold-off, + R100 = 530k)",
         {"1": "+5V", "2": "RCX3_M"})
    part(sh, g, R.format("1003"), "R100", "100k (hold-off, >= 369 ms)",
         {"1": "RCX3_M", "2": "RCX3"})
    sh.add_component("Jumper:SolderJumper_2_Open", "JP1",
                     "3 Hz limit (open = off)", at=g.next(),
                     footprint="Jumper:SolderJumper-2_P1.3mm_Open_RoundedPad1.0x1.5mm")
    sh.wire_pins("JP1", {"1": "HOLD_Q", "2": "HOLD"})
    part(sh, g, R.format("1003"), "R85", "100k (HOLD default low)",
         {"1": "HOLD", "2": "GND"})
    g.newrow()

    # ---- hard cap RC + shared threshold ------------------------------------
    part(sh, g, R.format("2323"), "R78", "232k 1% (hard cap)",
         {"1": "PULSE", "2": "CAP"})
    part(sh, g, "1206N104J500", "C83", "100nF C0G 1206 (hard cap)",
         {"1": "CAP", "2": "GND"})
    part(sh, g, "1N4148WST4", "D80", "1N4148W (cap reset)",
         {"1": "PULSE", "2": "CAP"}, expect=K_A)
    part(sh, g, R.format("5601"), "R88", "5.6k (THR top)",
         {"1": "+5V", "2": "THR_M"})
    part(sh, g, R.format("3300"), "R87", "330R (THR top trim)",
         {"1": "THR_M", "2": "THR"})
    part(sh, g, R.format("1002"), "R89", "10k (THR bot)",
         {"1": "THR", "2": "GND"})
    g.newrow()

    # ---- U24 LM2901: A hard cap, B pulse window, C watchdog, D bank reg --
    ic(sh, g, "LM2901DR", "U24", "LM2901 (cap/window/bank)",
       {"1": "RUN", "6": "CAP", "7": "THR",
        "2": "RUN", "4": "NQ1", "5": "THR",
        "14": "RUN", "8": "NQ2", "9": "THR",
        "13": "CHG_EN", "10": "BANK_DIV", "11": "REG_TH",
        "3": "+12V", "12": "GND"},
       decoupling=[dec("C87", "3", "+12V")])
    part(sh, g, R.format("2202"), "R90", "22k (bank reg top)",
         {"1": "+5V", "2": "REG_TH"})
    part(sh, g, R.format("1002"), "R91", "10k (bank reg bot 1)",
         {"1": "REG_TH", "2": "REG_M"})
    part(sh, g, R.format("5601"), "R92", "5.6k (bank reg bot 2)",
         {"1": "REG_M", "2": "GND"})
    part(sh, g, R.format("1004"), "R93", "1M (bank reg hysteresis)",
         {"1": "REG_TH", "2": "CHG_EN"})
    g.newrow()

    # ---- U23 LM2901: NTC hot / open ----------------------------------------
    ic(sh, g, "LM2901DR", "U23", "LM2901 (NTC hot/open)",
       {"1": "HOT_E", "7": "TH_E", "6": "NTC_E",
        "2": "LED_ABSENT", "5": "NTC_E", "4": "TH_OPEN",
        "14": "HOT_B", "9": "TH_B", "8": "NTC_B",
        "13": "RUN", "10": "NTC_B", "11": "TH_OPEN",
        "3": "+12V", "12": "GND"},
       decoupling=[dec("C86", "3", "+12V")])
    part(sh, g, R.format("1002"), "R95", "10k (emitter NTC bias)",
         {"1": "+5V", "2": "NTC_E"})
    part(sh, g, R.format("1002"), "R94", "10k (board NTC bias)",
         {"1": "+5V", "2": "NTC_B"})
    part(sh, g, "NCP18XH103F03RB", "RT1", "10k B3434 (at FET tabs)",
         {"1": "NTC_B", "2": "GND"})
    part(sh, g, "CC0603KRX7R9BB104", "C88", "100nF (NTC_E filter)",
         {"1": "NTC_E", "2": "GND"})
    g.newrow()
    part(sh, g, "CC0603KRX7R9BB104", "C89", "100nF (NTC_B filter)",
         {"1": "NTC_B", "2": "GND"})
    # hot comparators: TH on +, NTC on -, output high = hot (also when
    # unpowered / NTC shorted); 430k positive feedback = 81 C trip, 72 C release
    # (worst case ~84.0 C with LM2901 Vos 15 mV, review N2 and M1)
    for x, k, top, b1, b2, rf, pu, q in (("E", "emitter", "R96", "R97", "R101",
                                          "R102", "R103", "Q25"),
                                         ("B", "board", "R104", "R105", "R106",
                                          "R107", "R108", "Q26")):
        th, hot = f"TH_{x}", f"HOT_{x}"
        part(sh, g, R.format("1003"), top, f"100k (TH_{x} top)",
             {"1": "+5V", "2": th})
        part(sh, g, R.format("6801"), b1, f"6.8k (TH_{x} bot 1)",
             {"1": th, "2": f"TH_{x}_M"})
        part(sh, g, R.format("1002"), b2, f"10k (TH_{x} bot 2)",
             {"1": f"TH_{x}_M", "2": "GND"})
        part(sh, g, R.format("4303"), rf, f"430k (TH_{x} hysteresis)",
             {"1": hot, "2": th})
        g.newrow()
        part(sh, g, R.format("1002"), pu, f"10k (HOT_{x} pull-up)",
             {"1": "+5V", "2": hot})
        part(sh, g, "2N7002", q, f"2N7002 ({k} hot -> RUN low)",
             {"1": hot, "2": "GND", "3": "RUN"}, expect=NFET)
    part(sh, g, R.format("1003"), "R98", "100k (NTC open top)",
         {"1": "+5V", "2": "TH_OPEN"})
    part(sh, g, R.format("1004"), "R99", "1M (NTC open bot)",
         {"1": "TH_OPEN", "2": "GND"})
    part(sh, g, R.format("1002"), "R79", "10k (LED_ABSENT pull-up)",
         {"1": "+5V", "2": "LED_ABSENT"})
    g.newrow()
    part(sh, g, "2N7002", "Q24", "2N7002 (LED out -> RUN low)",
         {"1": "LED_ABSENT", "2": "GND", "3": "RUN"}, expect=NFET)
    part(sh, g, R.format("1002"), "R86", "10k (RUN pull-up)",
         {"1": "+5V", "2": "RUN"})
    testpoint(sh, g, "TP40", "PULSE")
    testpoint(sh, g, "TP41", "RUN")
    testpoint(sh, g, "TP42", "LED_ABSENT")
    g.newrow()
    for ref in ("R81", "R82"):
        sh.mark_dnp(ref)
    _libs.hier(sh, g, ["DIN_BUF", "FIRE", "PULSE", "RUN", "NTC_E", "NTC_B",
                       "LED_ABSENT", "CHG_EN", "BANK_DIV"])
    _libs.rails(sh, g, [("+12V", "power:+12V", False),
                        ("+5V", "power:+5V", False),
                        ("GND", "power:GND", False)])
    _libs.note(sh, g, "PHOTOSENSITIVE EPILEPSY WARNING: this fixture strobes.\n"
               "Flash can hurt eyes up close - do not look into the emitter.\n"
               "RUN high only if: PULSE window, DIN seen < 100 ms, pulse < 23 ms,\n"
               "NTCs ok (hardware hysteresis: trip 81 C, release 72 C; shorted NTC\n"
               "= hot, open NTC = LED_ABSENT / U23D), LED plug in. Any guard pulls\n"
               "RUN low; U5 sees PULSE/RUN only through 22k and cannot hold RUN up.")
    return sh


if __name__ == "__main__":
    sys.exit(_libs.run("guards_sheet", build, sys.argv[1:]))
