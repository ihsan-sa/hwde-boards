"""lumina-par2 `thermal` sheet: B6 over-temperature and open-sensor cut-off.
Two NTC channels: the emitter NTC on J4 (B3950 10k assumed) and on-board
RT1 NCP18XH103 (B3380). Each: 22k from +5V over (NTC || 47k) -> node,
39k + 1M hysteresis from node to EN_DRV into the hot comparator IN+, ref
1/16 x +5V (15k/1k) on IN-; open comparator: node vs 56/103 x +5V, with R74
470k from EN_DRV to that reference so it gives way when EN_DRV drops. LM2903
open-collector outputs wire-AND onto EN_DRV (10k/10k pull-up/down = 2.47 V,
C64 1 uF: holds EN low ~6 ms after +5V so the LM3409s skip the
3.0-3.7 V power-up window), which enables all four LM3409s.

SOURCE for kicad/thermal.kicad_sch. Refdes U7, U8, J4, RT1, R60-R74,
C60-C64; pwr_base=400. Hier: EN_DRV.

Pin ground truth (schlib --pins): LM2903 1 OUTA, 2 INA-, 3 INA+, 4 GND,
5 INB+, 6 INB-, 7 OUTB, 8 VCC. J4 B2B-XH-A 1 NTC, 2 GND.
Values: architecture/calcs.md (emitter trip 85.8 C / release 73.2 C; board
trip 86.2 C / release 71 C; LED sensor reads open below -10 C, clears above
-7 C).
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
from _libs import Grid, part, ic  # noqa: E402

LM2903 = {"1": "OUTA", "2": "INA-", "3": "INA+", "4": "GND", "5": "INB+",
          "6": "INB-", "7": "OUTB", "8": "VCC"}


def build() -> schlib.Sheet:
    sh = schlib.Sheet("thermal",
                      title="lumina-par2: NTC over-temperature / open-sensor cut-off",
                      paper="auto", date="2026-12-10", company="ai-ee",
                      pwr_base=400)
    g = Grid()

    # shared references and EN_DRV
    part(sh, g, "0603WAF1502T5E", "R68", "15k 1% (hot ref top)",
         {"1": "+5V", "2": "HOT_REF"})
    part(sh, g, "0603WAF1001T5E", "R69", "1k 1% (hot ref bot)",
         {"1": "HOT_REF", "2": "GND"})
    part(sh, g, "0603WAF4702T5E", "R70", "47k 1% (open ref top)",
         {"1": "+5V", "2": "OPEN_REF"})
    part(sh, g, "0603WAF5602T5E", "R71", "56k 1% (open ref bot)",
         {"1": "OPEN_REF", "2": "GND"})
    # R62/R63 and R66/R67 pull the sensor nodes down when EN_DRV drops, so the
    # shared open reference has to drop further or the open cut-off chatters.
    part(sh, g, "0603WAF4703T5E", "R74", "470k 1% (open ref hyst)",
         {"1": "OPEN_REF", "2": "EN_DRV"})
    part(sh, g, "0603WAF1002T5E", "R72", "10k (EN pull-up)",
         {"1": "+5V", "2": "EN_DRV"})
    part(sh, g, "0603WAF1002T5E", "R73", "10k (EN pull-down)",
         {"1": "EN_DRV", "2": "GND"})
    g.newrow()
    part(sh, g, "CL10A105KB8NNNC", "C64", "1uF (EN_DRV hold ~6 ms, review I4)",
         {"1": "EN_DRV", "2": "GND"})
    part(sh, g, "B2B-XH-A", "J4", "Emitter NTC (1 NTC, 2 GND)",
         {"1": "NTC_E", "2": "GND"})
    part(sh, g, "NCP18XH103F03RB", "RT1", "NCP18XH103 10k B3380",
         {"1": "NTC_B", "2": "GND"})
    g.newrow()

    for suf, u, cdec, cflt, r0 in (("E", "U7", "C60", "C62", 60),
                                   ("B", "U8", "C61", "C63", 64)):
        node = f"NTC_{suf}"
        top = ("0603WAF3002T5E", "30k 1% (NTC top, P8 THERMAL-3: trip 85 C)") if suf == "B" \
            else ("0603WAF2202T5E", "22k 1% (NTC top)")
        part(sh, g, top[0], f"R{r0}", top[1],
             {"1": "+5V", "2": node})
        part(sh, g, "0603WAF4702T5E", f"R{r0 + 1}", "47k 1% (NTC shunt)",
             {"1": node, "2": "GND"})
        part(sh, g, "CC0603KRX7R9BB104", cflt, "100nF (NTC filter)",
             {"1": node, "2": "GND"})
        part(sh, g, "0603WAF3902T5E", f"R{r0 + 2}", "39k 1% (hyst series)",
             {"1": node, "2": f"HOT_{suf}_IN"})
        part(sh, g, "0603WAF1004T5E", f"R{r0 + 3}", "1M 1% (hyst)",
             {"1": f"HOT_{suf}_IN", "2": "EN_DRV"})
        g.newrow()
        ic(sh, g, "LM2903DR2G", u, "LM2903DR2G",
           {"1": "EN_DRV", "2": "HOT_REF", "3": f"HOT_{suf}_IN", "4": "GND",
            "5": "OPEN_REF", "6": node, "7": "EN_DRV", "8": "+5V"},
           expect=LM2903,
           decoupling=[{"cap": cdec, "pin": "8", "rail": "+5V",
                        "value": "100nF", "lib_id": "aiee:CC0603KRX7R9BB104"}],
           caps_span=1, span=3)
        g.newrow()

    x, y = g.next()
    sh.hier_pin("EN_DRV", shape="passive", at=(x, y))
    x, y = g.next()
    for i, (net, sym) in enumerate((("+5V", "power:+5V"), ("GND", "power:GND"))):
        sh.power_flag(net, at=(x, round(y + i * 12.70, 2)), sym=sym, flag=False)

    _libs.apply_lcsc(sh)
    return sh


if __name__ == "__main__":
    sys.exit(_libs.run("thermal_sheet", build, sys.argv[1:]))
