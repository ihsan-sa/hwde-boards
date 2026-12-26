"""lumina-node `outputs` sheet: B5 four low-side MOSFET channels (UCC27524
drivers, BSC028N06LS3 G FETs, SS210 flyback, KF128 terminals) and two
pixel data outputs (SN74AHCT125 buffer, 330 R series, PESD5V0S1BA, 7 A
fused V+ with a cuttable bridge jumper).

SOURCE for kicad/outputs.kicad_sch (build output). Refdes U7-U9, Q4-Q7,
R30-R49, C30-C34, D30-D35, F2, F3, JP1, JP2, J3-J8; pwr_base=300.
Hier inputs from the main sheet: CH1..CH4, PIX1_IN, PIX2_IN.
Pin ground truth: schlib --pins (UCC27524 1 ENA 2 INA 3 GND 4 INB 5 OUTB
6 VDD 7 OUTA 8 ENB; AHCT125 1 1OE 2 1A 3 1Y ... 14 VCC; BSC028 1-3 S 4 G
5-9 D; SS210 1 K 2 A; J3-J6 1 VIN 2 CHn-; J7/J8 1 V+ 2 DATA 3 GND).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
BOARD = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))
import _libs  # noqa: E402

_libs.register(BOARD)
import schlib  # noqa: E402
from _libs import Grid, part  # noqa: E402

LCSC = {
    "U7": "C465729", "U9": "C465729", "U8": "C155176",
    "C30": "C14663", "C31": "C14663", "C34": "C14663",
    "C32": "C15849", "C33": "C15849",
    "R48": "C17930", "R49": "C17930", "D34": "C2827694", "D35": "C2827694",
    "F2": "C99548", "F3": "C99548", "J7": "C474953", "J8": "C474953",
}
for _i in range(6):
    LCSC[f"R{30 + _i}"] = "C25803"
for _i in range(4):
    LCSC[f"R{40 + _i}"] = "C22859"
    LCSC[f"R{44 + _i}"] = "C25804"
    LCSC[f"Q{4 + _i}"] = "C534316"
    LCSC[f"D{30 + _i}"] = "C14996"
    LCSC[f"J{3 + _i}"] = "C474952"
HIER_IN = ["CH1", "CH2", "CH3", "CH4", "PIX1_IN", "PIX2_IN"]
DRV_EXPECT = {"1": "ENA", "2": "INA", "3": "GND", "4": "INB", "5": "OUTB",
              "6": "VDD", "7": "OUTA", "8": "ENB"}


def build() -> schlib.Sheet:
    sh = schlib.Sheet("outputs",
                      title="lumina-node: 4x MOSFET channels, 2x pixel outputs",
                      paper="auto", date="2026-12-08", company="ai-ee",
                      pwr_base=300)
    g = Grid()

    # gate drivers on 5V_BUCK (enables tied high to VDD)
    for ref, a, b, cbig, csmall in (("U7", 1, 2, "C32", "C30"),
                                    ("U9", 3, 4, "C33", "C34")):
        sh.place_ic_with_decoupling(
            ref, "aiee:UCC27524DR", "UCC27524DR", at=g.next(2),
            pins={"1": "5V_BUCK", "2": f"CH{a}", "3": "GND", "4": f"CH{b}",
                  "5": f"CH{b}_G0", "6": "5V_BUCK", "7": f"CH{a}_G0",
                  "8": "5V_BUCK"},
            expect=DRV_EXPECT,
            decoupling=[
                {"cap": csmall, "pin": "6", "rail": "5V_BUCK", "value": "100nF",
                 "lib_id": "aiee:CC0603KRX7R9BB104"},
                {"cap": cbig, "pin": "6", "rail": "5V_BUCK", "value": "1uF",
                 "lib_id": "aiee:CL10A105KB8NNNC"},
            ],
            caps_at=g.next(), caps_dx=20.32)
    g.newrow()

    # input pull-downs (outputs low while the ESP32 boots)
    for i, net in enumerate(HIER_IN):
        part(sh, g, "0603WAF1003T5E", f"R{30 + i}", "100k",
             {"1": net, "2": "GND"})
    g.newrow()

    # four low-side channels
    for n in range(1, 5):
        k = n - 1
        part(sh, g, "0603WAF100JT5E", f"R{40 + k}", "10R",
             {"1": f"CH{n}_G0", "2": f"CH{n}_G"})
        part(sh, g, "0603WAF1002T5E", f"R{44 + k}", "10k",
             {"1": f"CH{n}_G", "2": "GND"})
        part(sh, g, "BSC028N06LS3G", f"Q{4 + k}", "BSC028N06LS3 G",
             {"1": "GND", "2": "GND", "3": "GND", "4": f"CH{n}_G",
              "5": f"CH{n}_D", "6": f"CH{n}_D", "7": f"CH{n}_D",
              "8": f"CH{n}_D", "9": f"CH{n}_D"},
             expect={"1": "S", "4": "G", "5": "D", "9": "D"})
        part(sh, g, "SS210", f"D{30 + k}", "SS210",
             {"1": "VIN", "2": f"CH{n}_D"}, expect={"1": "K", "2": "A"})
        part(sh, g, "KF128-5.08-2P", f"J{3 + k}", f"CH{n} (1 V+, 2 CH-)",
             {"1": "VIN", "2": f"CH{n}_D"})
        g.newrow()

    # pixel buffer: gates 1/2 used, 3/4 tied off (A low, OE high)
    sh.place_ic_with_decoupling(
        "U8", "aiee:SN74AHCT125DR", "SN74AHCT125DR", at=g.next(2),
        pins={"1": "GND", "2": "PIX1_IN", "3": "PIX1_BUF", "4": "GND",
              "5": "PIX2_IN", "6": "PIX2_BUF", "7": "GND", "8": "NC",
              "9": "GND", "10": "+5V", "11": "NC", "12": "GND",
              "13": "+5V", "14": "+5V"},
        expect={"2": "1A", "3": "1Y", "5": "2A", "6": "2Y", "7": "GND",
                "14": "VCC"},
        decoupling=[
            {"cap": "C31", "pin": "14", "rail": "+5V", "value": "100nF",
             "lib_id": "aiee:CC0603KRX7R9BB104"},
        ],
        caps_at=g.next())
    g.newrow()

    for p, (r, d, f, jp, j) in ((1, ("R48", "D34", "F2", "JP1", "J7")),
                                (2, ("R49", "D35", "F3", "JP2", "J8"))):
        part(sh, g, "1206W4F3300T5E", r, "330R 1206",
             {"1": f"PIX{p}_BUF", "2": f"PIX{p}_D"})
        part(sh, g, "PESD5V0S1BA_C2827694", d, "PESD5V0S1BA",
             {"1": f"PIX{p}_BUF", "2": "GND"})
        # 0451007.MRL symbol (C99548); keep the board's W2.6 land, whose
        # pads match the pulled W2.7 one to 6 um
        sh.add_component("aiee:0451007.MRL", f, "7A 0451007", at=g.next(),
                         footprint="aiee:FUSE-SMD_L6.1-W2.6")
        sh.wire_pins(f, {"1": "VIN", "2": f"PIX{p}_VF"})
        sh.add_component("Jumper:SolderJumper_2_Bridged", jp,
                         "Bridged (cut for 5V strip)", at=g.next(),
                         footprint="aiee:SolderJumper-2_Bridged_5A")
        sh.wire_pins(jp, {"1": f"PIX{p}_VF", "2": f"PIX{p}_V"})
        part(sh, g, "KF128-5.08-3P", j, f"PIX{p} (1 V+, 2 DATA, 3 GND)",
             {"1": f"PIX{p}_V", "2": f"PIX{p}_D", "3": "GND"})
        g.newrow()

    x, y = g.next()
    for i, net in enumerate(HIER_IN):
        sh.hier_pin(net, shape="input", at=(x, round(y + i * 7.62, 2)))
    x, y = g.next()
    for i, (net, sym) in enumerate((("VIN", "power:VCC"),
                                    ("5V_BUCK", "power:VCC"),
                                    ("+5V", "power:+5V"), ("GND", "power:GND"))):
        sh.power_flag(net, at=(x, round(y + i * 12.70, 2)), sym=sym, flag=False)

    _libs.set_lcsc(sh, LCSC)
    return sh


def main(argv=None) -> int:
    out_dir = Path(argv[0]) if argv else HERE.parents[1]
    try:
        sh = build()
        sch = sh.save(out_dir, project=False)
    except Exception as exc:  # noqa: BLE001
        print(json.dumps({"script": "gen.outputs_sheet", "status": "error",
                          "error": f"{type(exc).__name__}: {exc}"}))
        return 2
    print(json.dumps({"script": "gen.outputs_sheet", "status": "pass",
                      "files": [str(sch)]}))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
