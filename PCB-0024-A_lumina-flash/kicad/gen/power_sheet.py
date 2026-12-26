"""lumina-flash POWER sheet (B1, B2, B9 part): J1/J2 pass-through, F1, D1
reverse block, D2 TVS + VIN caps, U1 LMR16006X -> +12V, U2 78L05 -> +5V,
power LED, BLEED_HOLD divider (V+ present). Build: kicad/gen/root.py."""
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


def build() -> schlib.Sheet:
    sh = schlib.Sheet("power",
                      title="lumina-flash: input, reverse/TVS, 12 V buck, 5 V LDO",
                      paper="auto", date="2026-12-10", company="ai-ee",
                      pwr_base=100)
    g = Grid()

    # ---- B1 input: J1 in, J2 out (V+/GND/DATA pass-through) ------------
    part(sh, g, "KF128-5.08-3P", "J1", "KF128 IN (1 G, 2 D, 3 V+)",
         {"1": "GND", "2": "DIN_RAW", "3": "V+"})
    part(sh, g, "KF128-5.08-3P", "J2", "KF128 OUT (1 G, 2 D, 3 V+)",
         {"1": "GND", "2": "DOUT_RAW", "3": "V+"})
    part(sh, g, "0451004.MRL", "F1", "4 A 0451004 (own draw)",
         {"1": "V+", "2": "VIN_F"})
    part(sh, g, "SS56_C14651", "D1", "SS56B (reverse + one-way block)",
         {"1": "VIN", "2": "VIN_F"}, expect=K_A)
    part(sh, g, "SMBJ30A_C113998", "D2", "SMBJ30A", {"1": "VIN", "2": "GND"},
         expect={"1": "C", "2": "A"})
    part(sh, g, "RVT63V47M6X8", "C1", "47uF 63V", {"1": "VIN", "2": "GND"})
    g.newrow()
    part(sh, g, "FS32X225K101EGG", "C2", "2.2uF 100V", {"1": "VIN", "2": "GND"})
    part(sh, g, "CL21B104KCFNNNE", "C3", "100nF 100V", {"1": "VIN", "2": "GND"})
    part(sh, g, "0603WAF1003T5E", "R1", "100k (V+ present, top)",
         {"1": "VIN_F", "2": "BLEED_HOLD"})
    part(sh, g, "0603WAF2202T5E", "R2", "22k (V+ present, bot)",
         {"1": "BLEED_HOLD", "2": "GND"})
    g.newrow()

    # ---- B2 LMR16006X buck -> +12V --------------------------------------
    ic(sh, g, "LMR16006XDDCR", "U1", "LMR16006XDDCR",
       {"1": "CB", "2": "GND", "3": "FB12", "4": "VIN", "5": "VIN",
        "6": "SW12"},
       expect={"1": "CB", "2": "GND", "3": "FB", "4": "SHDN", "5": "VIN",
               "6": "SW"},
       decoupling=[
           dec("C4", "5", "VIN", "1uF 100V", "aiee:CL31B105KCHNNNE",
               "reg_input"),
           dec("C5", "5", "VIN", "100nF 100V", "aiee:CL21B104KCFNNNE",
               "reg_input"),
       ])
    g.newrow()
    part(sh, g, "CC0603KRX7R9BB104", "C6", "100nF (boot)",
         {"1": "CB", "2": "SW12"})
    part(sh, g, "SS210", "D3", "SS210", {"1": "SW12", "2": "GND"}, expect=K_A)
    part(sh, g, "SWPA6045S470MT", "L1", "47uH SWPA6045",
         {"1": "SW12", "2": "+12V"})
    for ref in ("C7", "C8"):
        part(sh, g, "CL31B105KCHNNNE", ref, "10uF 25V X5R 1206",
             {"1": "+12V", "2": "GND"}, fields={"LCSC Part": "C7503484"})
    part(sh, g, "0603WAF1473T5E", "R3", "147k 1% (FB top)",
         {"1": "+12V", "2": "FB12"})
    g.newrow()
    part(sh, g, "0603WAF1002T5E", "R4", "10k 1% (FB bot)",
         {"1": "FB12", "2": "GND"})
    ic(sh, g, "78L05G-AB3-R", "U2", "78L05 (SOT-89)",
       {"1": "+5V", "2": "GND", "3": "+12V"},
       expect={"1": "OUT", "2": "GND", "3": "IN"},
       decoupling=[
           dec("C9", "3", "+12V", "1uF 50V", "aiee:CL10A105KB8NNNC",
               "reg_input"),
           dec("C10", "1", "+5V", "4.7uF 16V", "aiee:CL10A475KO8NNNC",
               "reg_output"),
       ])
    part(sh, g, "0603WAF1001T5E", "R5", "1k (power LED)",
         {"1": "+5V", "2": "PWR_LED_A"})
    part(sh, g, "KT-0603R", "D4", "Red POWER LED",
         {"1": "PWR_LED_A", "2": "GND"}, expect={"1": "A", "2": "K"})
    g.newrow()
    testpoint(sh, g, "TP1", "VIN")
    testpoint(sh, g, "TP2", "+12V")
    testpoint(sh, g, "TP3", "+5V")
    testpoint(sh, g, "TP4", "GND")
    testpoint(sh, g, "TP5", "VIN_F", "VIN FUSED")
    g.newrow()

    _libs.hier(sh, g, ["DIN_RAW", "DOUT_RAW", "BLEED_HOLD"])
    _libs.rails(sh, g, [("V+", "power:VCC", True), ("VIN", "power:VCC", True),
                        ("+12V", "power:+12V", True), ("GND", "power:GND", True)])
    _libs.rails(sh, g, [("+5V", "power:+5V", False)])
    _libs.note(sh, g, "J1 IN / J2 OUT, KF128 5.08 mm: pin 1 G, pin 2 D (data), pin 3 V+.\n"
               "Both face out over the top edge (wire funnels at local +y).\n"
               "V+ and GND run J1 -> J2 as straight 8 A copper (unfused here;\n"
               "upstream fuse <= 8 A). F1/D1 feed only this fixture's own draw.")
    return sh


if __name__ == "__main__":
    sys.exit(_libs.run("power_sheet", build, sys.argv[1:]))
