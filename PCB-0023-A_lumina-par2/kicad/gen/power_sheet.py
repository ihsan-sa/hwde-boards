"""lumina-par2 `power` sheet: B1 input (J1/J2 KF128 pass-through, F1 3 A,
D1 SS56B series reverse diode, D2 SMBJ30A, bulk) and B2 LMR16006X 700 kHz
buck VIN -> +5V, power LED, test points.

SOURCE for kicad/power.kicad_sch (build output). Refdes (architecture/
sheets.md): J1-J2, F1, U1, L1, D1-D4, R1-R5, C1-C8, TP1-TP2; pwr_base=100.
Rails V+ / VIN / +5V / GND are global power symbols; VIN_F is local
(/power/VIN_F). Hier pins DIN_RAW / DOUT_RAW go to the data sheet.

Pin ground truth (schlib --pins on lib/aiee.kicad_sym + parts/<lcsc>.json):
  J1/J2 KF128-5.08-3P: 1 V+, 2 DATA, 3 GND (brief pinout).
  U1 LMR16006: 1 CB, 2 GND, 3 FB, 4 SHDN, 5 VIN, 6 SW.
  SS56B / SMBJ30A / SS210: pad 1 = K (band), 2 = A.  KT-0603R: 1 A, 2 K.
  C1 RVT63V47M6X8: pad 1 = + (chamfered corners on the pad-1 side).
Values: architecture/calcs.md (FB 120k/22k -> 4.94 V; EN 100k/9.1k -> on
at 14.6 V typ).
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve()
BOARD = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))
import _libs  # noqa: E402

_libs.register(BOARD)
import schlib  # noqa: E402
from _libs import Grid, part, ic, testpoint  # noqa: E402

K_A = {"1": "K", "2": "A"}


def build() -> schlib.Sheet:
    sh = schlib.Sheet("power",
                      title="lumina-par2: input, reverse/TVS protection, 5 V buck",
                      paper="auto", date="2026-12-10", company="ai-ee",
                      pwr_base=100)
    g = Grid()

    # ---- B1 input: J1 in, J2 out (V+/GND/DATA pass-through) ------------
    part(sh, g, "KF128-5.08-3P", "J1", "KF128 IN (1 V+, 2 DIN, 3 GND)",
         {"1": "V+", "2": "DIN_RAW", "3": "GND"})
    part(sh, g, "KF128-5.08-3P", "J2", "KF128 OUT (1 V+, 2 DOUT, 3 GND)",
         {"1": "V+", "2": "DOUT_RAW", "3": "GND"})
    part(sh, g, "0451004.MRL", "F1", "4A 0451004 (P8 POWER-2)",
         {"1": "V+", "2": "VIN_F"})
    part(sh, g, "SS56_C14651", "D1", "SS56B (reverse block)",
         {"1": "VIN", "2": "VIN_F"})
    part(sh, g, "SMBJ30A_C113998", "D2", "SMBJ30A", {"1": "VIN", "2": "GND"})
    part(sh, g, "RVT63V47M6X8", "C1", "47uF 63V", {"1": "VIN", "2": "GND"})
    g.newrow()
    part(sh, g, "FS32X225K101EGG", "C2", "2.2uF 100V", {"1": "VIN", "2": "GND"})
    part(sh, g, "CL21B104KCFNNNE", "C3", "100nF 100V", {"1": "VIN", "2": "GND"})
    g.newrow()

    # ---- B2 LMR16006X buck -> +5V (4.94 V) ------------------------------
    ic(sh, g, "LMR16006XDDCR", "U1", "LMR16006XDDCR",
       {"1": "BOOT", "2": "GND", "3": "FB", "4": "BUCK_EN", "5": "VIN",
        "6": "SW"},
       expect={"1": "CB", "2": "GND", "3": "FB", "4": "SHDN", "5": "VIN",
               "6": "SW"},
       decoupling=[
           {"cap": "C5", "pin": "5", "rail": "VIN", "value": "100nF 100V",
            "lib_id": "aiee:CL21B104KCFNNNE", "role": "reg_input"},
           {"cap": "C4", "pin": "5", "rail": "VIN", "value": "1uF 100V",
            "lib_id": "aiee:CL31B105KCHNNNE", "role": "reg_input"},
       ])
    g.newrow()
    part(sh, g, "CC0603KRX7R9BB104", "C6", "100nF (boot)",
         {"1": "BOOT", "2": "SW"})
    part(sh, g, "SS210", "D3", "SS210", {"1": "SW", "2": "GND"}, expect=K_A)
    part(sh, g, "SWPA6045S470MT", "L1", "47uH SWPA6045", {"1": "SW", "2": "+5V"})
    part(sh, g, "CL31A226KAHNNNE", "C7", "22uF 25V", {"1": "+5V", "2": "GND"})
    part(sh, g, "CL31A226KAHNNNE", "C8", "22uF 25V", {"1": "+5V", "2": "GND"})
    part(sh, g, "0603WAF1203T5E", "R1", "120k 1% (FB top)",
         {"1": "+5V", "2": "FB"})
    g.newrow()
    part(sh, g, "0603WAF2202T5E", "R2", "22k 1% (FB bot)",
         {"1": "FB", "2": "GND"})
    part(sh, g, "0603WAF1003T5E", "R3", "100k 1% (EN top)",
         {"1": "VIN", "2": "BUCK_EN"})
    part(sh, g, "0603WAF9101T5E", "R4", "9.1k 1% (EN bot)",
         {"1": "BUCK_EN", "2": "GND"})
    part(sh, g, "0603WAF1001T5E", "R5", "1k", {"1": "+5V", "2": "PWR_LED_A"})
    part(sh, g, "KT-0603R", "D4", "Red PWR LED",
         {"1": "PWR_LED_A", "2": "GND"}, expect={"1": "A", "2": "K"})
    g.newrow()
    testpoint(sh, g, "TP1", "VIN")
    testpoint(sh, g, "TP2", "+5V")
    testpoint(sh, g, "TP9", "GND")
    g.newrow()

    # ---- hier + rails ----------------------------------------------------
    x, y = g.next()
    for i, net in enumerate(("DIN_RAW", "DOUT_RAW")):
        sh.hier_pin(net, shape="passive", at=(x, round(y + i * 7.62, 2)))
    # PWR_FLAG on rails driven only by passive pins (J1/J2, D1, L1)
    x, y = g.next()
    rails = [("V+", "power:VCC", True), ("VIN", "power:VCC", True),
             ("+5V", "power:+5V", True), ("GND", "power:GND", True)]
    for i, (net, sym, flag) in enumerate(rails):
        sh.power_flag(net, at=(x, round(y + i * 12.70, 2)), sym=sym, flag=flag)
    # VIN_F is local, fed by F1 (passive) into D1 (passive): no power pin,
    # no flag needed

    _libs.apply_lcsc(sh)
    return sh


if __name__ == "__main__":
    sys.exit(_libs.run("power_sheet", build, sys.argv[1:]))
