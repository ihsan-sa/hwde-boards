"""lumina-par2 `data` sheet: B3 data in/out buffering (U2 LVC2G17, 100k DIN
pull-down; DIN 5.6k series (P8, was 10k) + D5/D6 1N4148WS clamp to +5V/GND; DOUT 330R +
D7 SMF5.0A clamp + R18 33R 2512 + F2 PTC (JK-nSMD005-60) series (P9 B-1, was
BZT52C5V6 + 1k: too slow for a 2 m chain); a 28 V miswire from the adjacent V+
terminal trips F2 - review W2, calcs.md "Data pin protection"; JP1 DIN source select, U6 SN65HVD3082E + J5 +
R13 all DNP) and B4 WS2814C pixel decoder (U3) whose four open-drain outputs
are pulled up and buffered by U4/U5 LVC2G17 into PWM1..PWM4 (shunt-FET
gates on the drivers sheet: output on -> PWM low -> LED on; no data or
power-up -> pull-up high -> shunt on -> LED off).

SOURCE for kicad/data.kicad_sch. Refdes U2-U6, R10-R18, D5-D7, F2, C10-C15, J5, JP1,
TP3-TP8; pwr_base=200. Hier: DIN_RAW, DOUT_RAW (power sheet J1.2/J2.2),
PWM1..PWM4 out.

Pin ground truth (schlib --pins):
  LVC2G17: 1 1A, 2 GND, 3 2A, 4 2Y, 5 VCC, 6 1Y.
  WS2814C: 1 OUTR, 2 OUTG, 3 OUTB, 4 GND, 5 DOUT, 6 DIN, 7 VDD, 8 OUTW.
  SN65HVD3082E: 1 R, 2 nRE, 3 DE, 4 D, 5 GND, 6 A, 7 B, 8 VCC.
  JP1 Jumper:SolderJumper_3_Bridged12: 1-2 bridged (DIN from J1), 2 common,
  3 = RS-485 receiver (cut 1-2, bridge 2-3 when U6 is fitted).
  1N4148WS: 1 K, 2 A.  SMF5.0A (SOD-123FL): 1 C, 2 A.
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

G17 = {"1": "1A", "2": "GND", "3": "2A", "4": "2Y", "5": "VCC", "6": "1Y"}
DEC = "aiee:CC0603KRX7R9BB104"


def build() -> schlib.Sheet:
    sh = schlib.Sheet("data",
                      title="lumina-par2: data buffer, WS2814C decoder, PWM gates",
                      paper="auto", date="2026-12-10", company="ai-ee",
                      pwr_base=200)
    g = Grid()

    # ---- DIN path --------------------------------------------------------
    part(sh, g, "0603WAF1003T5E", "R12", "100k (DIN pull-down)",
         {"1": "DIN_RAW", "2": "GND"})
    part(sh, g, "0603WAF5601T5E", "R10", "5.6k (DIN series, P8 DIGITAL-2; 28 V miswire 4 mA, 89 mW)",
         {"1": "DIN_RAW", "2": "DIN_R"})
    part(sh, g, "1N4148WST4", "D5", "1N4148WS (DIN clamp +5V)",
         {"1": "+5V", "2": "DIN_R"}, expect={"1": "K", "2": "A"})
    part(sh, g, "1N4148WST4", "D6", "1N4148WS (DIN clamp GND)",
         {"1": "DIN_R", "2": "GND"}, expect={"1": "K", "2": "A"})
    sh.add_component("Jumper:SolderJumper_3_Bridged12", "JP1",
                     "DIN src (1-2 J1, 2-3 RS-485)", at=g.next(),
                     footprint="Jumper:SolderJumper-3_P1.3mm_Bridged12_RoundedPad1.0x1.5mm")
    sh.wire_pins("JP1", {"1": "DIN_R", "2": "DIN_SEL", "3": "RS485_RO"})
    g.newrow()
    part(sh, g, "0603WAF3300T5E", "R11", "330R (DOUT, limits clamp current)",
         {"1": "DOUT_BUF", "2": "DOUT_CL"})
    part(sh, g, "SMF5.0A_C193402", "D7", "SMF5.0A (DOUT clamp, P9 B-1)",
         {"1": "DOUT_CL", "2": "GND"}, expect={"1": "C", "2": "A"})
    part(sh, g, "25121WF330JT4E", "R18", "33R 2512 1W (DOUT series, P9 B-1)",
         {"1": "DOUT_CL", "2": "DOUT_PF"})
    part(sh, g, "JK-NSMD005_60V", "F2", "PTC 50mA hold (DOUT miswire, P9 B-1)",
         {"1": "DOUT_PF", "2": "DOUT_RAW"})
    g.newrow()
    ic(sh, g, "SN74LVC2G17DBVR", "U2", "SN74LVC2G17DBVR",
       {"1": "DIN_SEL", "2": "GND", "3": "DOUT_INT", "4": "DOUT_BUF",
        "5": "+5V", "6": "DIN_BUF"}, expect=G17,
       decoupling=[{"cap": "C10", "pin": "5", "rail": "+5V", "value": "100nF",
                    "lib_id": DEC}], caps_span=1)
    ic(sh, g, "WS2814C", "U3", "WS2814C",
       {"1": "CH_R", "2": "CH_G", "3": "CH_B", "4": "GND", "5": "DOUT_INT",
        "6": "DIN_BUF", "7": "+5V", "8": "CH_W"},
       expect={"1": "OUTR", "2": "OUTG", "3": "OUTB", "4": "GND",
               "5": "DOUT", "6": "DIN", "7": "VDD", "8": "OUTW"},
       decoupling=[{"cap": "C11", "pin": "7", "rail": "+5V", "value": "100nF",
                    "lib_id": DEC}], caps_span=1)
    g.newrow()

    # ---- WS2814C outputs -> pull-ups -> U4/U5 -> PWM1..4 ----------------
    for i, ch in enumerate(("R", "G", "B", "W")):
        part(sh, g, "0603WAF1002T5E", f"R{14 + i}", "10k",
             {"1": "+5V", "2": f"CH_{ch}"})
    g.newrow()
    ic(sh, g, "SN74LVC2G17DBVR", "U4", "SN74LVC2G17DBVR",
       {"1": "CH_R", "2": "GND", "3": "CH_G", "4": "PWM2", "5": "+5V",
        "6": "PWM1"}, expect=G17,
       decoupling=[{"cap": "C12", "pin": "5", "rail": "+5V", "value": "100nF",
                    "lib_id": DEC}], caps_span=1)
    ic(sh, g, "SN74LVC2G17DBVR", "U5", "SN74LVC2G17DBVR",
       {"1": "CH_B", "2": "GND", "3": "CH_W", "4": "PWM4", "5": "+5V",
        "6": "PWM3"}, expect=G17,
       decoupling=[{"cap": "C13", "pin": "5", "rail": "+5V", "value": "100nF",
                    "lib_id": DEC}], caps_span=1)
    g.newrow()

    # ---- RS-485 option (all DNP) -----------------------------------------
    ic(sh, g, "SN65HVD3082EDR", "U6", "SN65HVD3082EDR DNP",
       {"1": "RS485_RO", "2": "GND", "3": "GND", "4": "GND", "5": "GND",
        "6": "RS485_A", "7": "RS485_B", "8": "+5V"},
       expect={"1": "R", "5": "GND", "6": "A", "7": "B", "8": "VCC"},
       decoupling=[{"cap": "C14", "pin": "8", "rail": "+5V",
                    "value": "100nF DNP", "lib_id": DEC}], caps_span=1)
    part(sh, g, "0603WAF1200T5E", "R13", "120R DNP (term)",
         {"1": "RS485_A", "2": "RS485_B"})
    part(sh, g, "MTP125-1102S1", "J5", "RS-485 A/B DNP",
         {"1": "RS485_A", "2": "RS485_B"})
    g.newrow()
    for ref in ("U6", "C14", "R13", "J5"):
        sh.mark_dnp(ref)

    # ---- test points -----------------------------------------------------
    testpoint(sh, g, "TP3", "DIN_BUF")
    testpoint(sh, g, "TP4", "DOUT_RAW")
    for n in range(1, 5):
        testpoint(sh, g, f"TP{4 + n}", f"PWM{n}")
    g.newrow()

    x, y = g.next()
    for i, net in enumerate(("DIN_RAW", "DOUT_RAW")):
        sh.hier_pin(net, shape="passive", at=(x, round(y + i * 7.62, 2)))
    x, y = g.next()
    for i in range(4):
        sh.hier_pin(f"PWM{i + 1}", shape="output",
                    at=(x, round(y + i * 7.62, 2)))
    x, y = g.next()
    for i, (net, sym) in enumerate((("+5V", "power:+5V"), ("GND", "power:GND"))):
        sh.power_flag(net, at=(x, round(y + i * 12.70, 2)), sym=sym, flag=False)

    _libs.apply_lcsc(sh)
    return sh


if __name__ == "__main__":
    sys.exit(_libs.run("data_sheet", build, sys.argv[1:]))
