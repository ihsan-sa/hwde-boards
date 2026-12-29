"""esp32c3-node rev B `power` sheet: B1 USB-C socket with its clamps and
current limiter, B2 MCP73831 charger and LM66200 switch-over, B3 RT9080-33
LDO, B6 battery socket with its reverse guard, battery sense divider.

What changed from PCB-0020-A:
- B6 is new: a cell plugged in backwards is cut off (Q2, Q3, R8, R9,
  R23-R26, C7). A had nothing there.
- U6 sits between VBUS and the new rail +5V. It limits the current, and it
  turns off when an adapter puts out more than 7.6 V (6.8 to 8.45 V). Between
  5.4 V and that it holds +5V at 5.4 V, but slowly: a fast jump gets through
  for some microseconds. On A, VBUS fed the board bare (verify
  `input_unfused`).
- U7 picks +5V or VBAT for VSYS and lets neither feed the other. It replaces
  Q1, D3 and the 100k R5. R5 is now part of U6's enable divider.
- D4 clamps CC1 and CC2 (verify `esd_unclamped`). D1 stands off 6.0 V, not
  5.0 V, because USB allows VBUS up to 5.5 V.
- C3 went from 1 uF to 10 uF (verify `ldo_reverse_path`), R3 from 5.1k to 10k.

SOURCE for kicad/power.kicad_sch (build output). Refdes ranges
(architecture/sheets.md): J1-J2, U2-U4, U6, U7, Q1-Q9, D1-D9, R1-R9, R20-R29,
C1-C9; pwr_base=100. Rails VBUS / +5V / VBAT / VSYS / +3V3 / GND are global
power symbols (bare names). Cross-sheet signals USB_DP, USB_DM, VBAT_SENSE
leave through hierarchical pins and become root labels /USB_DP, /USB_DM,
/VBAT_SENSE.

Pin ground truth (schlib --pins on lib/aiee.kicad_sym + parts/<lcsc>.json):
  J1 TYPE-C-31-M-12 (C165948): A4B9/B4A9 = VBUS, A1B12/B1A12 = GND (ganged
     pads), A5 CC1, B5 CC2, A6/B6 DP1/DP2, A7/B7 DN1/DN2, A8/B8 SBU, 1-4 EH
     shell legs -> GND.
  D1 SMF6.0A (C2857264): pin 1 = C, cathode, pin 2 = A.
  D4 PESD5V0U2BT (TECH PUBLIC C2905622): two two-way 5 V surge diodes, one
     line each on pins 1 and 2, both returned to pin 3.
  U4 USBLC6-2SC6 (C7519): 1/6 = I/O1 (internally common), 3/4 = I/O2,
     2 = GND, 5 = VBUS.
  U6 TPS25200DRVR (C128401): 1 OUT, 2 ILIM, 3 FAULT (open drain, unused),
     4 EN, 5 GND, 6 IN, 7 thermal pad = GND.
  U2 MCP73831T-2ACI/OT (C424093): 1 STAT, 2 VSS, 3 VBAT, 4 VDD, 5 PROG.
  U7 LM66200DRLR (C3235556): 1, 5 GND, 2, 7 VOUT, 3 VIN1, 4 ON (active low),
     6 VIN2, 8 ST (open drain, unused).
  U3 RT9080-33GJ5 (C841192): 1 VIN, 2 GND, 3 EN, 4 NC, 5 VOUT.
  Q2, Q3 AO3400A (C20917): 1 G, 2 S, 3 D.
  J2 S2B-PH-SM4-TB: 1, 2 contacts (1 = +), 3, 4 mechanical tabs.

Circuit (architecture/blocks.md):
- Independent 5.1k Rd per CC pin; USBLC6 on both D+/D- rows.
- D1 is ahead of U6. U6 is rated 20 V at IN, and D1 clamps at 10.3 V.
- R5/R20 2.2k/2.2k do two jobs. They empty VBUS once the cable is out, and
  they put half of VBUS on EN, which must stay under 7 V. U6 turns itself off
  when VBUS falls under 2.32 V (typical: 2.35 V less 30 mV) and starts its
  slow ramp again at 2.35 V. EN is sure to be on from 3.8 V (1.9 V at the pin)
  and sure to be off under 1.2 V (0.6 V at the pin).
- R21 120k sets U6's limit, about 0.8 A.
- C6 with R22 in series damps +5V when a cable goes in.
- RPROG 10k -> 100 mA. STAT LED: +5V -> R4 1k -> D2 -> STAT (lit while
  charging, STAT low).
- U7: ON on GND keeps it on; the higher input wins.
- Battery guard: Q2 is in the cell's minus wire. A cell the right way round
  turns it on through R26 and R8. A cell the wrong way round lifts CELL_NEG,
  and that turns Q3 on, which holds Q2's gate and VBAT at GND. R23 and R24
  limit the current until Q2 is off. C7 slows the first edge.
- U3 EN tied to VSYS (EN must not float, DS Enable). C4 1 uF.
- R6/R7 1M/1M + C5 100 nF: VBAT/2 into U1 IO3.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve()
BOARD = HERE.parents[2]
REPO = HERE.parents[3]
sys.path.insert(0, str(REPO / ".claude" / "skills" / "hwde" / "scripts"))
sys.path.insert(0, str(HERE.parent))

import _libs  # noqa: E402

_libs.register(BOARD)

import schlib  # noqa: E402

FP = "aiee"
V_100N = "100nF 50V X7R"
V_1U = "1uF 50V X5R"
V_4U7 = "4.7uF 16V X5R"
V_10U = "10uF 25V X5R"
SOT23 = f"{FP}:SOT-23_L2.9-W1.3-P1.90-LS2.4-BR"
SOT23_3 = f"{FP}:SOT-23-3_L2.9-W1.3-P1.90-LS2.4-BR"

LCSC = {
    "J1": "C165948", "R1": "C23186", "R2": "C23186", "D1": "C2857264",
    "D4": "C2905622", "U4": "C7519",
    "U6": "C128401", "C8": "C14663", "R5": "C4190", "R20": "C4190",
    "R21": "C25808", "C6": "C15850", "R22": "C25271",
    "C1": "C19666", "U2": "C424093", "C2": "C19666",
    "R3": "C25804", "D2": "C2286", "R4": "C21190",
    "J2": "C295747", "C7": "C15849", "R23": "C25334", "R24": "C25334",
    "Q2": "C20917", "Q3": "C20917", "R8": "C22775", "R9": "C4190",
    "R25": "C25819", "R26": "C25271",
    "U7": "C3235556", "C3": "C15850",
    "U3": "C841192", "C4": "C15849", "R6": "C22935", "R7": "C22935",
    "C5": "C14663",
}


def build() -> schlib.Sheet:
    sh = schlib.Sheet("power",
                      title="esp32c3-node: USB-C in, LiPo charger, power path, 3V3 LDO",
                      paper="A3", rev="B", date="2026-12-29", company="ai-ee",
                      pwr_base=100)

    def r(ref, lib, value, at, one, two, fp="R0603"):
        sh.add_component(f"aiee:{lib}", ref, value, at=at,
                         footprint=f"{FP}:{fp}")
        sh.wire_pins(ref, {"1": one, "2": two})

    # ---- J1 USB-C receptacle (USB 2.0 device, default-USB sink) ---------
    sh.add_component("aiee:TYPE-C-31-M-12", "J1", "TYPE-C-31-M-12",
                     at=(50.80, 101.60),
                     footprint=f"{FP}:USB-C_SMD-TYPE-C-31-M-12_1",
                     expect={"A4B9": "VBUS", "B4A9": "VBUS",
                             "A1B12": "GND", "B1A12": "GND",
                             "A5": "CC1", "B5": "CC2", "A6": "DP1",
                             "B6": "DP2", "A7": "DN1", "B7": "DN2",
                             "A8": "SBU1", "B8": "SBU2",
                             "1": "EH", "2": "EH", "3": "EH", "4": "EH"})
    sh.wire_pins("J1", {
        "A4B9": "VBUS", "B4A9": "VBUS", "A1B12": "GND", "B1A12": "GND",
        "1": "GND", "2": "GND", "3": "GND", "4": "GND",
        "A5": "CC1", "B5": "CC2",
        # both rows of the reversible plug joined (sheets.md contract)
        "A6": "USB_DP", "B6": "USB_DP", "A7": "USB_DM", "B7": "USB_DM",
        # SBU: no alternate mode on a USB 2.0 device
        "A8": "NC", "B8": "NC",
    })

    # ---- CC: one independent 5.1k Rd per pin, D4 clamps both -------------
    r("R1", "0603WAF5101T5E", "5.1k 1%", (101.60, 63.50), "CC1", "GND")
    r("R2", "0603WAF5101T5E", "5.1k 1%", (101.60, 76.20), "CC2", "GND")
    sh.add_component("aiee:PESD5V0U2BT", "D4", "PESD5V0U2BT",
                     at=(50.80, 50.80), footprint=SOT23,
                     expect={"1": "1", "2": "2", "3": "3"})
    sh.wire_pins("D4", {"1": "CC1", "2": "CC2", "3": "GND"})

    # ---- VBUS TVS at the receptacle (pin 1 cathode -> VBUS) -------------
    sh.add_component("aiee:SMF6.0A_C2857264", "D1", "SMF6.0A TVS 6V",
                     at=(101.60, 101.60),
                     footprint=f"{FP}:SOD-123FL_L2.8-W1.9-LS3.7-RD",
                     expect={"1": "C", "2": "A"})
    sh.wire_pins("D1", {"1": "VBUS", "2": "GND"})

    # ---- U4 USBLC6-2SC6 on D+/D- (pass-through 1<->6, 3<->4) ------------
    sh.add_component("aiee:USBLC6-2SC6", "U4", "USBLC6-2SC6",
                     at=(101.60, 139.70),
                     footprint=f"{FP}:SOT-23-6_L2.9-W1.6-P0.95-LS2.8-BL")
    sh.wire_pins("U4", {"1": "USB_DP", "6": "USB_DP",
                        "3": "USB_DM", "4": "USB_DM",
                        "2": "GND", "5": "VBUS"})

    # ---- U6 TPS25200: VBUS -> +5V, limited and cut off -------------------
    # FAULT is open drain and nothing reads it.
    sh.place_ic_with_decoupling(
        "U6", "aiee:TPS25200DRVR", "TPS25200DRVR",
        at=(50.80, 190.50),
        pins={"1": "+5V", "2": "ILIM", "3": "NC", "4": "U6_EN",
              "5": "GND", "6": "VBUS", "7": "GND"},
        footprint=f"{FP}:WSON-6_L2.0-W2.0-P0.65-TL-EP",
        expect={"1": "OUT", "2": "ILIM", "3": "~{FAULT}", "4": "EN",
                "5": "GND", "6": "IN", "7": "EP"},
        decoupling=[
            {"cap": "C8", "pin": "6", "rail": "VBUS", "value": V_100N,
             "lib_id": "aiee:CC0603KRX7R9BB104", "footprint": f"{FP}:C0603"},
        ],
        caps_at=(101.60, 165.10))
    r("R5", "0603WAF2201T5E", "2.2k", (101.60, 177.80), "VBUS", "U6_EN")
    r("R20", "0603WAF2201T5E", "2.2k", (101.60, 190.50), "U6_EN", "GND")
    r("R21", "0603WAF1203T5E", "120k 1% (0.8A limit)", (101.60, 203.20),
      "ILIM", "GND")
    # C6 in series with R22, across +5V
    r("R22", "0805W8F100KT5E", "1R", (152.40, 203.20), "+5V", "DAMP", "R0805")
    sh.add_component("aiee:CL21A106KAYNNNE", "C6", V_10U,
                     at=(152.40, 215.90), footprint=f"{FP}:C0805")
    sh.wire_pins("C6", {"1": "DAMP", "2": "GND"})

    # ---- U2 MCP73831 charger --------------------------------------------
    # C1 4.7u at VDD, behind U6. C2 4.7u at VBAT (DS: >= 4.7 uF output for
    # stability without battery).
    sh.place_ic_with_decoupling(
        "U2", "aiee:MCP73831T-2ACI_OT", "MCP73831T-2ACI/OT",
        at=(165.10, 76.20),
        pins={"1": "CHG_STAT", "2": "GND", "3": "VBAT", "4": "+5V",
              "5": "PROG"},
        footprint=f"{FP}:SOT-23-5_L3.0-W1.7-P0.95-LS2.8-BL",
        expect={"1": "STAT", "2": "VSS", "3": "VBAT", "4": "VDD",
                "5": "PROG"},
        decoupling=[
            {"cap": "C1", "pin": "4", "rail": "+5V", "value": V_4U7,
             "lib_id": "aiee:CL10A475KO8NNNC", "footprint": f"{FP}:C0603"},
            {"cap": "C2", "pin": "3", "rail": "VBAT", "value": V_4U7,
             "lib_id": "aiee:CL10A475KO8NNNC", "footprint": f"{FP}:C0603"},
        ],
        caps_at=(152.40, 127.00), caps_dx=20.32)
    r("R3", "0603WAF1002T5E", "10k 1% (RPROG)", (215.90, 50.80),
      "PROG", "GND")
    # STAT LED: +5V -> R4 -> D2 anode, D2 cathode -> STAT (sinks to light)
    r("R4", "0603WAF1001T5E", "1k", (215.90, 76.20), "+5V", "CHG_LED_A")
    sh.add_component("aiee:KT-0603R", "D2", "Red LED (charging)",
                     at=(215.90, 101.60),
                     footprint=f"{FP}:LED-SMD_L1.6-W0.8-R-RD",
                     expect={"1": "A", "2": "K"})
    sh.wire_pins("D2", {"1": "CHG_LED_A", "2": "CHG_STAT"})

    # ---- J2 LiPo JST-PH 2-pin (pin 1 = +) and its reverse guard ----------
    sh.add_component("aiee:S2B-PH-SM4-TB", "J2", "JST-PH 2P LiPo",
                     at=(266.70, 50.80),
                     footprint=f"{FP}:CONN-SMD_P2.00_S2B-PH-SM4-TB-LF-SN")
    # 3/4 are the mechanical reinforcement tabs - no electrical function
    sh.wire_pins("J2", {"1": "VBAT", "2": "CELL_NEG", "3": "NC", "4": "NC"})
    sh.add_component("aiee:CL10A105KB8NNNC", "C7", V_1U,
                     at=(266.70, 76.20), footprint=f"{FP}:C0603")
    sh.wire_pins("C7", {"1": "VBAT", "2": "CELL_NEG"})
    # the cell's current: J2.2 -> R23 -> R24 -> Q2 -> GND
    r("R23", "1206W4F100LT5E", "0.1R 1%", (266.70, 88.90),
      "CELL_NEG", "CELL_NEG1", "R1206")
    r("R24", "1206W4F100LT5E", "0.1R 1%", (266.70, 101.60),
      "CELL_NEG1", "CELL_NEG2", "R1206")
    sh.add_component("aiee:AO3400A", "Q2", "AO3400A",
                     at=(266.70, 127.00), footprint=SOT23_3,
                     expect={"1": "G", "2": "S", "3": "D"})
    sh.wire_pins("Q2", {"1": "Q2_G", "2": "GND", "3": "CELL_NEG2"})
    # Q3 turns on when CELL_NEG rises: it holds CELL_OK, and so Q2's gate, low
    sh.add_component("aiee:AO3400A", "Q3", "AO3400A",
                     at=(266.70, 152.40), footprint=SOT23_3,
                     expect={"1": "G", "2": "S", "3": "D"})
    sh.wire_pins("Q3", {"1": "Q3_G", "2": "GND", "3": "CELL_OK"})
    r("R26", "0805W8F100KT5E", "1R", (215.90, 127.00), "VBAT", "CELL_OK",
      "R0805")
    r("R8", "0603WAF1000T5E", "100R", (215.90, 139.70), "CELL_OK", "Q2_G")
    r("R9", "0603WAF2201T5E", "2.2k", (215.90, 152.40), "CELL_NEG", "Q3_G")
    r("R25", "0603WAF4702T5E", "47k", (215.90, 165.10), "Q3_G", "GND")

    # ---- U7 LM66200: the higher of +5V and VBAT feeds VSYS ---------------
    # ON to GND = always on (DS Table 7-1). ST is open drain, unused.
    sh.place_ic_with_decoupling(
        "U7", "aiee:LM66200DRLR", "LM66200DRLR",
        at=(330.20, 50.80),
        pins={"1": "GND", "2": "VSYS", "3": "+5V", "4": "GND",
              "5": "GND", "6": "VBAT", "7": "VSYS", "8": "NC"},
        footprint=f"{FP}:SOT-583-8_L2.1-W1.2-P0.50-LS1.6-BL",
        expect={"1": "GND", "2": "VOUT", "3": "VIN1", "4": "~{ON}",
                "5": "GND", "6": "VIN2", "7": "VOUT", "8": "ST"},
        decoupling=[])

    # ---- U3 RT9080-33 LDO ------------------------------------------------
    sh.place_ic_with_decoupling(
        "U3", "aiee:RT9080-33GJ5", "RT9080-33GJ5",
        at=(330.20, 101.60),
        pins={"1": "VSYS", "2": "GND", "3": "VSYS", "4": "NC",
              "5": "+3V3"},
        footprint=f"{FP}:TSOT-23-5_L2.9-W1.6-P0.95-LS2.8-BL",
        expect={"1": "VIN", "2": "GND", "3": "EN", "4": "NC", "5": "VOUT"},
        decoupling=[
            {"cap": "C3", "pin": "1", "rail": "VSYS", "value": V_10U,
             "lib_id": "aiee:CL21A106KAYNNNE", "footprint": f"{FP}:C0805"},
            {"cap": "C4", "pin": "5", "rail": "+3V3", "value": V_1U,
             "lib_id": "aiee:CL10A105KB8NNNC", "footprint": f"{FP}:C0603"},
        ],
        caps_at=(317.50, 139.70), caps_dx=20.32)

    # ---- battery sense divider -> U1 IO3 ---------------------------------
    r("R6", "0603WAF1004T5E", "1M 1%", (152.40, 177.80),
      "VBAT", "VBAT_SENSE")
    r("R7", "0603WAF1004T5E", "1M 1%", (152.40, 190.50),
      "VBAT_SENSE", "GND")
    sh.add_component("aiee:CC0603KRX7R9BB104", "C5", V_100N,
                     at=(203.20, 190.50), footprint=f"{FP}:C0603")
    sh.wire_pins("C5", {"1": "VBAT_SENSE", "2": "GND"})

    # ---- cross-sheet signals --------------------------------------------
    sh.hier_pin("USB_DP", shape="bidirectional", at=(50.80, 228.60))
    sh.hier_pin("USB_DM", shape="bidirectional", at=(50.80, 241.30))
    sh.hier_pin("VBAT_SENSE", shape="output", at=(50.80, 254.00))

    # ---- rails -----------------------------------------------------------
    # VBUS and GND see only passive/power_in pins -> PWR_FLAG here.
    # +5V is driven by U6 pin 1, VSYS by U7 pin 2, VBAT by U2 pin 3 and +3V3
    # by U3 pin 5 (all power_out): no flag.
    sh.power_flag("VBUS", at=(127.00, 241.30), sym="power:VBUS", flag=True)
    sh.power_flag("GND", at=(127.00, 254.00), sym="power:GND", flag=True)
    sh.power_flag("+5V", at=(190.50, 228.60), sym="power:+5V", flag=False)
    sh.power_flag("VBAT", at=(190.50, 241.30), sym="power:VBUS", flag=False)
    sh.power_flag("VSYS", at=(190.50, 254.00), sym="power:VBUS", flag=False)
    sh.power_flag("+3V3", at=(254.00, 241.30), sym="power:+3V3", flag=False)

    for ref, code in LCSC.items():
        sh.sch.components.get(ref).set_property("LCSC", code)
    return sh


def main(argv=None) -> int:
    out_dir = Path(argv[0]) if argv else HERE.parents[1]
    try:
        sh = build()
        sch = sh.save(out_dir, project=False)
    except Exception as exc:  # noqa: BLE001
        print(json.dumps({"script": "gen.power_sheet", "status": "error",
                          "error": f"{type(exc).__name__}: {exc}"}))
        return 2
    print(json.dumps({"script": "gen.power_sheet", "status": "pass",
                      "files": [str(sch)], "hier_pins": sorted(sh.hier_pins),
                      "decoupling_associations": len(sh.decoupling)}))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
