"""lumina-flash DATA sheet (B3, B4, B5): DIN input clamp, U3 LVC2G17 buffer,
U4 WS2814C pixel decoder, DOUT driver + protection, U5 CH32V003 supervisor,
PWM_REF RC filter, BANK_ADC divider, J5 SWIO. Build: kicad/gen/root.py."""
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


def build() -> schlib.Sheet:
    sh = schlib.Sheet("data",
                      title="lumina-flash: data in/out, WS2814 decoder, CH32V003",
                      paper="auto", date="2026-12-10", company="ai-ee",
                      pwr_base=200)
    g = Grid()

    # ---- B3 DIN input clamp -> U3A ------------------------------------
    part(sh, g, R.format("5601"), "R30", "5.6k (DIN series)",
         {"1": "DIN_RAW", "2": "DIN_R"})
    part(sh, g, "1N4148WST4", "D30", "1N4148W (clamp to +5V)",
         {"1": "+5V", "2": "DIN_R"}, expect=K_A)
    part(sh, g, "1N4148WST4", "D31", "1N4148W (clamp to GND)",
         {"1": "DIN_R", "2": "GND"}, expect=K_A)
    part(sh, g, R.format("1003"), "R32", "100k (DIN idle pull-down)",
         {"1": "DIN_RAW", "2": "GND"})
    g.newrow()
    ic(sh, g, "SN74LVC2G17DBVR", "U3", "SN74LVC2G17",
       {"1": "DIN_R", "2": "GND", "3": "DOUT_INT", "4": "DOUT_BUF",
        "5": "+5V", "6": "DIN_BUF"},
       expect={"1": "1A", "2": "GND", "3": "2A", "4": "2Y", "5": "VCC",
               "6": "1Y"},
       decoupling=[dec("C30", "5", "+5V")])
    ic(sh, g, "WS2814C", "U4", "WS2814C (re-driver only, outputs unused)",
       {"1": "NC", "2": "NC", "3": "NC", "4": "GND", "5": "DOUT_INT",
        "6": "DIN_BUF", "7": "WS_VDD", "8": "NC"},
       expect={"1": "OUTR", "2": "OUTG", "3": "OUTB", "4": "GND",
               "5": "DOUT", "6": "DIN", "7": "VDD", "8": "OUTW"},
       decoupling=[dec("C31", "7", "WS_VDD")])
    part(sh, g, R.format("220J"), "R37", "22R (WS2814C VDD filter)",
         {"1": "+5V", "2": "WS_VDD"})
    g.newrow()

    # ---- B3 DOUT driver + protection ------------------------------------
    part(sh, g, R.format("3300"), "R31", "330R (DOUT series)",
         {"1": "DOUT_BUF", "2": "DOUT_CL"})
    part(sh, g, "SMF5.0A_C193402", "D32", "SMF5.0A (DOUT clamp)",
         {"1": "DOUT_CL", "2": "GND"}, expect={"1": "C", "2": "A"})
    part(sh, g, "25121WF330JT4E", "R33", "33R 2512 (DOUT fault absorb)",
         {"1": "DOUT_CL", "2": "DOUT_PF"})
    part(sh, g, "JK-NSMD005_60V", "F30", "0.05 A PTC 60V (50 mA hold)",
         {"1": "DOUT_PF", "2": "DOUT_RAW"})
    g.newrow()

    # ---- B5 CH32V003 supervisor ------------------------------------------
    # U5 only requests (FIRE, PWM_RAW). Every guard net reaches it through
    # a series resistor so a stuck/rogue output cannot hold PULSE, RUN,
    # DIN_BUF (watchdog) or the NTC nodes against the hardware.
    # CH32V003F4U6 (QFN-20): the F4P6's pin k is this case's pin k-3, and the
    # pad under the chip (21) is VSS too.
    ch_pins = {"4": "GND", "21": "GND", "6": "+5V", "18": "DIN_MCU",
               "1": "NRST", "7": "FIRE", "9": "LED_CHG", "10": "PWM_RAW",
               "11": "NTC_B_MCU", "12": "PULSE_MCU", "13": "RUN_MCU",
               "15": "SWIO", "16": "BANK_ADC", "17": "NTC_E_MCU"}
    for p in ("19", "20", "2", "3", "5", "8", "14"):
        ch_pins[p] = "NC"
    ic(sh, g, "CH32V003F4U6", "U5", "CH32V003F4U6", ch_pins,
       expect={"1": "PD7", "4": "VSS", "6": "VDD", "7": "PC0", "9": "PC2",
               "10": "PC3", "11": "PC4", "12": "PC5", "13": "PC6",
               "15": "PD1", "16": "PD2", "17": "PD3", "18": "PD4",
               "21": "VSS"},
       decoupling=[dec("C32", "6", "+5V"),
                   dec("C33", "6", "+5V", "1uF", "aiee:CL21B105KAFNNNE")])
    part(sh, g, R.format("1003"), "R40", "100k (FIRE default low)",
         {"1": "FIRE", "2": "GND"})
    part(sh, g, R.format("1002"), "R42", "10k (NRST pull-up)",
         {"1": "+5V", "2": "NRST"})
    g.newrow()
    part(sh, g, R.format("2202"), "R110", "22k (PULSE read-back)",
         {"1": "PULSE", "2": "PULSE_MCU"})
    part(sh, g, R.format("2202"), "R111", "22k (RUN read-back)",
         {"1": "RUN", "2": "RUN_MCU"})
    part(sh, g, R.format("5601"), "R112", "5.6k (DIN read)",
         {"1": "DIN_BUF", "2": "DIN_MCU"})
    g.newrow()
    part(sh, g, R.format("1003"), "R113", "100k (NTC_E read)",
         {"1": "NTC_E", "2": "NTC_E_MCU"})
    part(sh, g, "CL10B103KB8NNNC", "C90", "10nF (NTC_E ADC)",
         {"1": "NTC_E_MCU", "2": "GND"})
    part(sh, g, R.format("1003"), "R114", "100k (NTC_B read)",
         {"1": "NTC_B", "2": "NTC_B_MCU"})
    part(sh, g, "CL10B103KB8NNNC", "C91", "10nF (NTC_B ADC)",
         {"1": "NTC_B_MCU", "2": "GND"})
    g.newrow()
    part(sh, g, R.format("1001"), "R41", "1k (charged LED)",
         {"1": "LED_CHG", "2": "CHG_LED_A"})
    part(sh, g, "KT-0603R", "D5", "BANK CHARGED LED",
         {"1": "CHG_LED_A", "2": "GND"}, expect={"1": "A", "2": "K"})
    part(sh, g, "PZ254V-11-03P_C2937625", "J5", "SWIO (1 +5V, 2 SWIO, 3 GND)",
         {"1": "+5V", "2": "SWIO", "3": "GND"})
    g.newrow()

    # ---- B4 PWM_RAW -> 2-pole RC -> PWM_REF ------------------------------
    part(sh, g, R.format("5601"), "R34", "5.6k (PWM RC 1)",
         {"1": "PWM_RAW", "2": "PWM_F1"})
    part(sh, g, "CL10B103KB8NNNC", "C34", "10nF (PWM RC 1)",
         {"1": "PWM_F1", "2": "GND"})
    part(sh, g, R.format("5601"), "R35", "5.6k (PWM RC 2)",
         {"1": "PWM_F1", "2": "PWM_REF"})
    part(sh, g, "CC0603KRX7R9BB104", "C35", "100nF (PWM RC 2)",
         {"1": "PWM_REF", "2": "GND"})
    part(sh, g, R.format("3300"), "R36", "330R (REF scale)",
         {"1": "PWM_REF", "2": "GND"})
    g.newrow()
    # ---- BANK_ADC divider --------------------------------------------------
    part(sh, g, R.format("1003"), "R38", "100k (bank ADC top)",
         {"1": "BANK", "2": "BANK_ADC"})
    part(sh, g, R.format("1002"), "R39", "10k (bank ADC bot)",
         {"1": "BANK_ADC", "2": "GND"})
    part(sh, g, "CC0603KRX7R9BB104", "C36", "100nF (ADC filter)",
         {"1": "BANK_ADC", "2": "GND"})
    testpoint(sh, g, "TP10", "DIN_BUF", "DATA IN")
    testpoint(sh, g, "TP11", "PWM_REF", "PWM REF")
    testpoint(sh, g, "TP12", "FIRE", "PULSE CMD")
    g.newrow()
    testpoint(sh, g, "TP13", "DOUT_RAW", "DATA OUT")
    testpoint(sh, g, "TP43", "NRST", "RESET")
    _libs.hier(sh, g, ["DIN_RAW", "DOUT_RAW", "DIN_BUF", "FIRE", "PULSE",
                       "RUN", "NTC_E", "NTC_B", "PWM_REF"])
    _libs.rails(sh, g, [("+5V", "power:+5V", False),
                        ("GND", "power:GND", False),
                        ("BANK", "power:VCC", False)])
    # WS_VDD is +5V through the R37 22R filter: a passive feed, so flag it
    _libs.rails(sh, g, [("WS_VDD", None, True)])
    _libs.note(sh, g, "WLED: SK6812 RGBW (strobe on W).\n"
               "Controller maps this fixture as one RGBW pixel; U5 decodes the\n"
               "first 32 bits, W byte 0 -> non-zero = one flash at that level\n"
               "(PC3 PWM -> PWM_REF), FIRE high starts U21A one-shot.\n"
               "U4 only re-drives the chain (DOUT), its outputs are unused.")
    return sh


if __name__ == "__main__":
    sys.exit(_libs.run("data_sheet", build, sys.argv[1:]))
