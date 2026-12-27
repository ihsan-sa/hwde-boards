"""lumina-par2 `drivers` sheet: B5 four LM3409HV P-FET constant-current
bucks (one per LED channel) with shunt-FET PWM dimming, one IADJ divider per
channel and the J3 B8B-XH-A LED connector (anodes LEDn_A, cathodes to GND).

SOURCE for kicad/drivers.kicad_sch. Channel n = 1..4, k = n-1:
  U1n LM3409HV, Q1n FDN5618P (P-FET), Q2n DMN6075S (shunt), D1n SS210,
  L1n 47 uH, R(100+20k)..R(112+20k), C(100+10k)..C(105+10k),
  D(14+n) ROFF2 diode (+5V -> 750k -> COFF, bounds toff while shunted),
  D(18+n) ROFF1 diode (LEDn_A -> 56k -> COFF, blocks COFF discharge into a
  shunted output).
  R(110+20k)/R(111+20k)/C(104+10k): own IADJ divider 3.9k/1k + 100n
  (350 mA option: top 3.9k -> 6.2k for strings < 3 V, 7.5k for >= 3 V;
  corrected 2026-12-27, see architecture/calcs.md).
  R(112+20k)/C(105+10k): 10R + 22n 100V snubber LEDn_A -> GND (review W5).
Shared: J3. pwr_base=300. Hier in: PWM1..PWM4, EN_DRV.

Pin ground truth (schlib --pins):
  LM3409HV: 1 UVLO, 2 IADJ, 3 EN, 4 COFF, 5 GND, 6 PGATE, 7 CSN, 8 CSP,
  9 VCC, 10 VIN, 11 EP (= GND).  FDN5618P / DMN6075S: 1 G, 2 S, 3 D.
  SS210 / 1N4148WS: 1 K, 2 A.  J3: 1 R+ 2 R- 3 G+ 4 G- 5 B+ 6 B- 7 W+ 8 W-.
Values: architecture/calcs.md (RSNS 4x1R = 0.25 R, IL-MAX 0.81 A,
ROFF1 56k / ROFF2 750k / COFF 100p C0G (P8: was 5.1M / 68p) (COFF pin <= 0.85 mA at 48.4 V),
UVLO 120k/10k -> 16.2 V on).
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

LM3409 = {"1": "UVLO", "2": "IADJ", "3": "EN", "4": "COFF", "5": "GND",
          "6": "PGATE", "7": "CSN", "8": "CSP", "9": "VCC", "10": "VIN"}
FET = {"1": "G", "2": "S", "3": "D"}
K_A = {"1": "K", "2": "A"}


def build() -> schlib.Sheet:
    sh = schlib.Sheet("drivers",
                      title="lumina-par2: 4x LM3409HV CC buck, shunt PWM dimming",
                      paper="auto", date="2026-12-10", company="ai-ee",
                      pwr_base=300)
    g = Grid()

    for n in range(1, 5):
        k = n - 1
        r = 100 + 20 * k
        c = 100 + 10 * k
        ic(sh, g, "LM3409HVMYX_NOPB", f"U1{n}", "LM3409HVMYX",
           {"1": f"UVLO{n}", "2": f"IADJ{n}", "3": "EN_DRV", "4": f"COFF{n}",
            "5": "GND", "6": f"PGATE{n}", "7": f"CSN{n}", "8": "VIN",
            "9": f"VCC{n}", "10": "VIN", "11": "GND"},
           expect=LM3409,
           decoupling=[
               {"cap": f"C{c + 1}", "pin": "10", "rail": "VIN",
                "value": "100nF 100V", "lib_id": "aiee:CL21B104KCFNNNE",
                "role": "reg_input"},
               {"cap": f"C{c}", "pin": "10", "rail": "VIN",
                "value": "2.2uF 100V", "lib_id": "aiee:FS32X225K101EGG",
                "role": "reg_input"},
           ])
        part(sh, g, "CL10A105KB8NNNC", f"C{c + 2}", "1uF (VIN-VCC)",
             {"1": "VIN", "2": f"VCC{n}"})
        part(sh, g, "0603CG101J500NT", f"C{c + 3}", "100pF C0G (COFF, P8 POWER-4/THERMAL-1)",
             {"1": f"COFF{n}", "2": "GND"})
        g.newrow()
        for j in range(4):
            part(sh, g, "1206W4F100KT5E", f"R{r + j}", "1R 1206 (RSNS/4)",
                 {"1": "VIN", "2": f"CSN{n}"})
        part(sh, g, "0603WAF1203T5E", f"R{r + 4}", "120k 1% (UVLO top)",
             {"1": "VIN", "2": f"UVLO{n}"})
        part(sh, g, "0603WAF1002T5E", f"R{r + 5}", "10k 1% (UVLO bot)",
             {"1": f"UVLO{n}", "2": "GND"})
        g.newrow()
        part(sh, g, "FDN5618P", f"Q1{n}", "FDN5618P",
             {"1": f"PGATE{n}", "2": f"CSN{n}", "3": f"SW{n}"}, expect=FET)
        part(sh, g, "SS210", f"D1{n}", "SS210", {"1": f"SW{n}", "2": "GND"},
             expect=K_A)
        part(sh, g, "SWPA6045S470MT", f"L1{n}", "47uH SWPA6045",
             {"1": f"SW{n}", "2": f"LED{n}_A"})
        part(sh, g, "DMN6075S-7", f"Q2{n}", "DMN6075S (shunt)",
             {"1": f"SH{n}_G", "2": "GND", "3": f"LED{n}_A"}, expect=FET)
        part(sh, g, "0603WAF220JT5E", f"R{r + 6}", "22R",
             {"1": f"PWM{n}", "2": f"SH{n}_G"})
        part(sh, g, "0603WAF1003T5E", f"R{r + 7}", "100k",
             {"1": f"SH{n}_G", "2": "GND"})
        g.newrow()
        part(sh, g, "1N4148WST4", f"D{18 + n}", "1N4148WS (ROFF1)",
             {"1": f"ROFF{n}_K", "2": f"LED{n}_A"}, expect=K_A)
        part(sh, g, "0603WAF5602T5E", f"R{r + 8}", "56k 1% (ROFF1)",
             {"1": f"ROFF{n}_K", "2": f"COFF{n}"})
        part(sh, g, "1N4148WST4", f"D{14 + n}", "1N4148WS (ROFF2)",
             {"1": f"ROFF2_{n}_K", "2": "+5V"}, expect=K_A)
        part(sh, g, "0603WAF7503T5E", f"R{r + 9}", "750k (ROFF2, P8 DIGITAL-4)",
             {"1": f"ROFF2_{n}_K", "2": f"COFF{n}"})
        g.newrow()
        # own IADJ divider: 1 mA, 0.8k Thevenin -> pin-current error 4 mV
        part(sh, g, "0603WAF3901T5E", f"R{r + 10}",
             "3.9k 1% (IADJ top; 350 mA: 7.5k Vf<3V / 8.2k Vf>=3V)",
             {"1": "+5V", "2": f"IADJ{n}"})
        part(sh, g, "0603WAF1001T5E", f"R{r + 11}", "1k 1% (IADJ bot)",
             {"1": f"IADJ{n}", "2": "GND"})
        part(sh, g, "CC0603KRX7R9BB104", f"C{c + 4}", "100nF (IADJ)",
             {"1": f"IADJ{n}", "2": "GND"})
        # output snubber: harness L ring at shunt turn-off < 15 V peak
        part(sh, g, "0603WAF100JT5E", f"R{r + 12}", "10R (snubber)",
             {"1": f"LED{n}_A", "2": f"SNUB{n}"})
        part(sh, g, "CC0603KRX7R0BB223", f"C{c + 5}", "22nF 100V (snubber)",
             {"1": f"SNUB{n}", "2": "GND"})
        g.newrow()

    part(sh, g, "B8B-XH-A", "J3", "LED R+ R- G+ G- B+ B- W+ W-",
         {"1": "LED1_A", "2": "GND", "3": "LED2_A", "4": "GND",
          "5": "LED3_A", "6": "GND", "7": "LED4_A", "8": "GND"})
    g.newrow()

    x, y = g.next()
    for i in range(4):
        sh.hier_pin(f"PWM{i + 1}", shape="input",
                    at=(x, round(y + i * 7.62, 2)))
    sh.hier_pin("EN_DRV", shape="passive", at=(x, round(y + 4 * 7.62, 2)))
    x, y = g.next()
    for i, (net, sym) in enumerate((("VIN", "power:VCC"), ("+5V", "power:+5V"),
                                    ("GND", "power:GND"))):
        sh.power_flag(net, at=(x, round(y + i * 12.70, 2)), sym=sym, flag=False)

    _libs.apply_lcsc(sh)
    return sh


if __name__ == "__main__":
    sys.exit(_libs.run("drivers_sheet", build, sys.argv[1:]))
