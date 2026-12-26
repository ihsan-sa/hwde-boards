"""lumina-flash CHARGER sheet (B5, B6): U10 LM3409HV constant-current bank
charger, C40-C45 60 mF bank, switched bleed Q11 + R50-R55, bleed/charge
interlocks Q12-Q14, BANK_DIV. Build: kicad/gen/root.py."""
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
    sh = schlib.Sheet("charger",
                      title="lumina-flash: LM3409 bank charger, 60 mF bank, bleed",
                      paper="auto", date="2026-12-10", company="ai-ee",
                      pwr_base=300)
    g = Grid()

    # ---- B5 LM3409HV P-FET constant-off-time buck ------------------------
    ic(sh, g, "LM3409HVMYX_NOPB", "U10", "LM3409HVMY",
       {"1": "UVLO", "2": "NC", "3": "CHG_EN", "4": "COFF", "5": "GND",
        "6": "PGATE", "7": "CSN", "8": "VIN", "9": "VCC10", "10": "VIN",
        "11": "GND"},
       expect={"1": "UVLO", "2": "IADJ", "3": "EN", "4": "COFF", "5": "GND",
               "6": "PGATE", "7": "CSN", "8": "CSP", "9": "VCC", "10": "VIN",
               "11": "EP"},
       decoupling=[
           dec("C46", "10", "VIN", "2.2uF 100V", "aiee:FS32X225K101EGG",
               "reg_input"),
           dec("C47", "10", "VIN", "2.2uF 100V", "aiee:FS32X225K101EGG",
               "reg_input"),
       ])
    part(sh, g, "CL10A105KB8NNNC", "C48", "1uF (VCC, ref. to CSN)",
         {"1": "CSN", "2": "VCC10"})   # Q10 Qg > 30 nC: data sheet 8.3.7
    part(sh, g, "HoYH1206-1W-130mR", "R60", "130m 1W (Ipk sense)",
         {"1": "VIN", "2": "CSN"})
    part(sh, g, "AOD409", "Q10", "AOD409 -60V P-FET",
         {"1": "PGATE", "2": "SW", "3": "CSN"},
         expect={"1": "G", "2": "D", "3": "S"})
    g.newrow()
    part(sh, g, "SS56_C14651", "D10", "SS56B (catch)",
         {"1": "SW", "2": "GND"}, expect=K_A)
    part(sh, g, "SMDRI127-330MT", "L10", "33uH SMDRI127",
         {"1": "SW", "2": "BANK"})
    part(sh, g, R.format("1003"), "R61", "100k (UVLO top)",
         {"1": "VIN", "2": "UVLO"})
    part(sh, g, R.format("1002"), "R62", "10k (UVLO bot)",
         {"1": "UVLO", "2": "GND"})
    part(sh, g, R.format("1002"), "R63", "10k (EN pull-up)",
         {"1": "+5V", "2": "CHG_EN"})
    part(sh, g, "0603CG471J500NT", "C49", "470pF C0G (COFF)",
         {"1": "COFF", "2": "GND"})
    g.newrow()
    part(sh, g, R.format("2262"), "R64", "22.6k 1% (ROFF from BANK)",
         {"1": "BANK", "2": "COFF"})
    part(sh, g, R.format("2203"), "R65", "220k (ROFF2 from +12V)",
         {"1": "+12V", "2": "ROFF2_D"})
    part(sh, g, "1N4148WST4", "D12", "1N4148W (ROFF2)",
         {"1": "COFF", "2": "ROFF2_D"}, expect=K_A)
    part(sh, g, R.format("1003"), "R66", "100k (BANK_DIV top)",
         {"1": "BANK", "2": "BANK_DIV"})
    part(sh, g, R.format("1002"), "R67", "10k (BANK_DIV bot)",
         {"1": "BANK_DIV", "2": "GND"})
    g.newrow()

    # ---- bank: 6 x 10 mF 35 V snap-in -----------------------------------
    for i in range(6):
        part(sh, g, "LGU1V103MELA", f"C{40 + i}", "10mF 35V LGU snap-in",
             {"1": "BANK", "2": "GND"})
    g.newrow()

    # ---- B6 switched bleed -------------------------------------------------
    for i in range(6):
        part(sh, g, "25121WJ0102T4E", f"R{50 + i}", "1k 2512 1W (bleed)",
             {"1": "BANK", "2": "BLEED_D"})
    g.newrow()
    part(sh, g, "DMN6075S-7", "Q11", "DMN6075S (bleed switch)",
         {"1": "BLEED_G", "2": "GND", "3": "BLEED_D"}, expect=NFET)
    part(sh, g, R.format("1004"), "R56", "1M (bleed default on)",
         {"1": "BANK", "2": "BLEED_G"})
    part(sh, g, "BZT52C12_C43491", "D11", "BZT52C12 (gate clamp)",
         {"1": "BLEED_G", "2": "GND"}, expect=K_A)
    part(sh, g, "2N7002", "Q12", "2N7002 (hold bleed off)",
         {"1": "BLEED_HOLD", "2": "GND", "3": "BLEED_G"}, expect=NFET)
    part(sh, g, "2N7002", "Q13", "2N7002 (LED out -> bleed)",
         {"1": "LED_ABSENT", "2": "GND", "3": "BLEED_HOLD"}, expect=NFET)
    part(sh, g, "2N7002", "Q14", "2N7002 (LED out -> no charge)",
         {"1": "LED_ABSENT", "2": "GND", "3": "CHG_EN"}, expect=NFET)
    g.newrow()
    testpoint(sh, g, "TP20", "BANK", "BANK V")
    testpoint(sh, g, "TP21", "CHG_EN")
    _libs.hier(sh, g, ["BLEED_HOLD", "LED_ABSENT", "CHG_EN", "BANK_DIV"])
    _libs.rails(sh, g, [("BANK", "power:VCC", True),
                        ("VIN", "power:VCC", False),
                        ("+12V", "power:+12V", False),
                        ("+5V", "power:+5V", False),
                        ("GND", "power:GND", False)])
    _libs.note(sh, g, "Bank charges to 23.0 V (U24D, EN low), releases at 22.5 V.\n"
               "Bleed defaults ON (R56/D11); held off only while V+ present\n"
               "and the LED plug is in. 23 V / 60 mF -> 5 V in ~15 s.")
    return sh


if __name__ == "__main__":
    sys.exit(_libs.run("charger_sheet", build, sys.argv[1:]))
