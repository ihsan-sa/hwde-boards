"""lumina-node `main` sheet: B4 ESP32-WROOM-32E, USB-C + USBLC6 + CH340C
USB-UART, DTR/RTS auto-reset, RESET/BOOT buttons, status LED.

SOURCE for kicad/main.kicad_sch (build output). Refdes U1, U5, U6, J2,
Q2, Q3, SW1, SW2, R20-R28, C20-C25, D21; pwr_base=200.
Hier outputs to the outputs sheet: CH1..CH4, PIX1_IN, PIX2_IN.

WLED pin map (board guide): CH1 IO32, CH2 IO33, CH3 IO25, CH4 IO26,
PIX1 IO16, PIX2 IO17, status LED IO19 (active high), BOOT IO0.
Pin ground truth: schlib --pins (ESP32-WROOM-32E 1..39, TYPE-C-31-M-12
A*/B*/EH, CH340C 1..16, S8050 1 B 2 E 3 C, KT-0603R 1 A 2 K,
TS-1187A 1-2 one side / 3-4 other).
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
    "U1": "C701341", "C20": "C15850", "C21": "C14663", "R20": "C25804",
    "R21": "C25804", "R24": "C25804", "R25": "C25804", "C22": "C15849",
    "C23": "C15849", "SW1": "C318884", "SW2": "C318884", "J2": "C165948",
    "R22": "C23186", "R23": "C23186", "U5": "C7519", "U6": "C7464026",
    "C24": "C14663", "C25": "C15849", "Q2": "C2146", "Q3": "C2146",
    "R26": "C23179", "R27": "C23179", "R28": "C23138", "D21": "C2286",
}
HIER_OUT = ["CH1", "CH2", "CH3", "CH4", "PIX1_IN", "PIX2_IN"]


def build() -> schlib.Sheet:
    sh = schlib.Sheet("main",
                      title="lumina-node: ESP32-WROOM-32E, USB-C CH340C, auto-reset",
                      paper="auto", date="2026-12-08", company="ai-ee",
                      pwr_base=200)
    g = Grid()

    esp = {str(n): "NC" for n in range(1, 40)}
    esp.update({"1": "GND", "15": "GND", "38": "GND", "39": "GND",
                "2": "+3V3", "3": "EN", "25": "IO0",
                "8": "CH1", "9": "CH2", "10": "CH3", "11": "CH4",
                "27": "PIX1_IN", "28": "PIX2_IN", "31": "STATUS",
                "34": "U1_RXD0", "35": "U1_TXD0"})
    sh.place_ic_with_decoupling(
        "U1", "aiee:ESP32-WROOM-32E", "ESP32-WROOM-32E-N4", at=g.next(2),
        pins=esp,
        expect={"2": "3V3", "3": "EN", "8": "IO32", "9": "IO33",
                "10": "IO25", "11": "IO26", "25": "IO0", "27": "IO16",
                "28": "IO17", "31": "IO19", "34": "RXD0", "35": "TXD0"},
        decoupling=[
            {"cap": "C20", "pin": "2", "rail": "+3V3", "value": "10uF 25V",
             "lib_id": "aiee:CL21A106KAYNNNE"},
            {"cap": "C21", "pin": "2", "rail": "+3V3", "value": "100nF",
             "lib_id": "aiee:CC0603KRX7R9BB104"},
        ],
        caps_at=g.next(2), caps_dx=20.32)
    g.newrow()

    # EN RC + RESET, IO0 pull-up + BOOT
    part(sh, g, "0603WAF1002T5E", "R20", "10k", {"1": "+3V3", "2": "EN"})
    part(sh, g, "CL10A105KB8NNNC", "C22", "1uF", {"1": "EN", "2": "GND"})
    part(sh, g, "TS-1187A-B-A-B", "SW1", "RESET",
         {"1": "EN", "2": "EN", "3": "GND", "4": "GND"})
    part(sh, g, "0603WAF1002T5E", "R21", "10k", {"1": "+3V3", "2": "IO0"})
    part(sh, g, "TS-1187A-B-A-B", "SW2", "BOOT",
         {"1": "IO0", "2": "IO0", "3": "GND", "4": "GND"})
    g.newrow()

    # auto-reset (Espressif DevKitC): Q2 DTR->EN, Q3 RTS->IO0
    part(sh, g, "S8050_C2146", "Q2", "S8050",
         {"1": "Q2_B", "2": "RTS", "3": "EN"},
         expect={"1": "B", "2": "E", "3": "C"})
    part(sh, g, "0603WAF1002T5E", "R24", "10k", {"1": "DTR", "2": "Q2_B"})
    part(sh, g, "S8050_C2146", "Q3", "S8050",
         {"1": "Q3_B", "2": "DTR", "3": "IO0"},
         expect={"1": "B", "2": "E", "3": "C"})
    part(sh, g, "0603WAF1002T5E", "R25", "10k", {"1": "RTS", "2": "Q3_B"})
    part(sh, g, "0603WAF4700T5E", "R26", "470R",
         {"1": "CH_TXD", "2": "U1_RXD0"})
    part(sh, g, "0603WAF4700T5E", "R27", "470R",
         {"1": "U1_TXD0", "2": "CH_RXD"})
    g.newrow()

    # USB-C (UFP, USB2): Rd 5.1k on each CC, SBU open, shell to GND
    part(sh, g, "TYPE-C-31-M-12", "J2", "USB-C", span=2, pins={
        "A1B12": "GND", "B1A12": "GND", "A4B9": "VBUS", "B4A9": "VBUS",
        "A5": "CC1", "B5": "CC2", "A6": "USB_DP", "B6": "USB_DP",
        "A7": "USB_DM", "B7": "USB_DM", "A8": "NC", "B8": "NC",
        "1": "GND", "2": "GND", "3": "GND", "4": "GND"})
    part(sh, g, "0603WAF5101T5E", "R22", "5.1k", {"1": "CC1", "2": "GND"})
    part(sh, g, "0603WAF5101T5E", "R23", "5.1k", {"1": "CC2", "2": "GND"})
    part(sh, g, "CL10A105KB8NNNC", "C23", "1uF", {"1": "VBUS", "2": "GND"})
    part(sh, g, "USBLC6-2SC6", "U5", "USBLC6-2SC6",
         {"1": "USB_DP", "6": "USB_DP", "3": "USB_DM", "4": "USB_DM",
          "2": "GND", "5": "VBUS"})
    g.newrow()

    ch = {str(n): "NC" for n in (7, 8, 9, 10, 11, 12, 15)}
    ch.update({"1": "GND", "2": "CH_TXD", "3": "CH_RXD", "4": "+3V3",
               "5": "USB_DP", "6": "USB_DM", "13": "DTR", "14": "RTS",
               "16": "+3V3"})
    sh.place_ic_with_decoupling(
        "U6", "aiee:CH340C", "CH340C", at=g.next(2), pins=ch,
        expect={"2": "TXD", "3": "RXD", "4": "V3", "5": "D+", "6": "D-",
                "13": "~{DTR}", "14": "~{RTS}", "16": "VCC"},
        decoupling=[
            {"cap": "C24", "pin": "16", "rail": "+3V3", "value": "100nF",
             "lib_id": "aiee:CC0603KRX7R9BB104"},
            {"cap": "C25", "pin": "16", "rail": "+3V3", "value": "1uF",
             "lib_id": "aiee:CL10A105KB8NNNC"},
        ],
        caps_at=g.next(2), caps_dx=20.32)
    g.newrow()

    # status LED IO19 (active high)
    part(sh, g, "0603WAF3300T5E", "R28", "330R", {"1": "STATUS", "2": "STAT_A"})
    part(sh, g, "KT-0603R", "D21", "KT-0603R red",
         {"1": "STAT_A", "2": "GND"}, expect={"1": "A", "2": "K"})
    g.newrow()

    x, y = g.next()
    for i, net in enumerate(HIER_OUT):
        sh.hier_pin(net, shape="output", at=(x, round(y + i * 7.62, 2)))
    x, y = g.next()
    sh.power_flag("+3V3", at=(x, y), sym="power:+3V3", flag=False)
    sh.power_flag("GND", at=(x, y + 12.70), sym="power:GND", flag=False)
    # VBUS is driven only by J2 (passive): the flag lives here
    sh.power_flag("VBUS", at=(x, y + 25.40), sym="power:VBUS", flag=True)

    _libs.set_lcsc(sh, LCSC)
    return sh


def main(argv=None) -> int:
    out_dir = Path(argv[0]) if argv else HERE.parents[1]
    try:
        sh = build()
        sch = sh.save(out_dir, project=False)
    except Exception as exc:  # noqa: BLE001
        print(json.dumps({"script": "gen.main_sheet", "status": "error",
                          "error": f"{type(exc).__name__}: {exc}"}))
        return 2
    print(json.dumps({"script": "gen.main_sheet", "status": "pass",
                      "files": [str(sch)]}))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
