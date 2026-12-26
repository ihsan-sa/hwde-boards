"""lumina-node `power` sheet: B1 input protection (J1, F1, LM74700 + Q1
ideal diode, TVS, bulk), B2 TPS54360 5.3 V buck, B3 5V_SYS diode-OR and
LDL1117 3V3 LDO, power LED, test points.

SOURCE for kicad/power.kicad_sch (build output). Refdes (architecture/
sheets.md): J1, F1, U2-U4, Q1, D1-D6, L1, R1-R8, C1-C15, TP1-TP5;
pwr_base=100. Rails VIN_RAW / VIN_FUSE / VIN / 5V_BUCK / +5V / +3V3 / VBUS /
GND are global power symbols (bare names, constraints.json).

Pin ground truth (schlib --pins on lib/aiee.kicad_sym + parts/<lcsc>.json):
  J1 DB910-7.62-2P: 1 = +, 2 = -.  F1 XF-507P: 1-2 one clip, 3-4 the other.
  U2 LM74700: 1 VCAP, 2 GND, 3 EN, 4 CATHODE, 5 GATE, 6 ANODE.
  Q1 BSC030N08NS5: 1-3 S, 4 G, 5-8 D.
  U3 TPS54360: 1 BOOT, 2 VIN, 3 EN, 4 RT/CLK, 5 FB, 6 COMP, 7 GND, 8 SW, 9 EP.
  U4 LDL1117: 1 GND, 2/4 VOUT, 3 VIN.
  Diodes SS34/SS210/SMCJ28A: 1 = K, 2 = A. SMBJ26CA bidirectional.
  KT-0603R: 1 = A, 2 = K. C1/C2 polarized: 1 = +.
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
    "J1": "C395876", "F1": "C668119", "D6": "C123932", "U2": "C2941042",
    "Q1": "C501507", "D1": "C693618", "C15": "C21122", "C14": "C14663",
    "C7": "C14663", "C1": "C54321630", "C2": "C54321630", "C3": "C28233",
    "C6": "C28233", "U3": "C44377", "L1": "C68434", "D2": "C14996",
    "C4": "C13585", "C5": "C13585", "C8": "C1622", "C9": "C14858",
    "C10": "C12891", "C11": "C12891", "C13": "C1779",
    "R1": "C23206", "R2": "C25804", "R3": "C165760", "R4": "C23162",
    "R5": "C23137", "R6": "C23184", "D3": "C8678", "D4": "C8678",
    "U4": "C435835", "C12": "C1779", "D5": "C2286", "R8": "C21190",
    "TP1": "C172771", "TP2": "C172771", "TP3": "C172771", "TP4": "C172771", "TP5": "C172771",
}


def build() -> schlib.Sheet:
    sh = schlib.Sheet("power",
                      title="lumina-node: input protection, 5.3 V buck, 5V_SYS OR, 3V3 LDO",
                      paper="auto", date="2026-12-08", company="ai-ee",
                      pwr_base=100)
    g = Grid()

    # ---- B1 input: J1 -> F1 (ATO 15 A) -> Q1/U2 ideal diode -> VIN -------
    part(sh, g, "DB910-7.62-2P", "J1", "DB910-7.62 12-24V IN",
         {"1": "VIN_RAW", "2": "GND"})
    part(sh, g, "XF-507P", "F1", "XF-507P (fit ATO 15A)",
         {"1": "VIN_RAW", "2": "VIN_RAW", "3": "VIN_FUSE", "4": "VIN_FUSE"})
    # bidirectional clamp before the FET: a reversed supply does not conduct.
    # SMBJ26CA (Vc 42.1 V): with VIN at 25.2 V, U2 CATHODE-ANODE <= 67.3 V
    # on a negative unplug transient (75 V abs max); SMBJ28CA left 73.4 V
    part(sh, g, "SMBJ26CA_C123932", "D6", "SMBJ26CA",
         {"1": "VIN_FUSE", "2": "GND"})
    part(sh, g, "BSC030N08NS5", "Q1", "BSC030N08NS5",
         {"1": "VIN_FUSE", "2": "VIN_FUSE", "3": "VIN_FUSE", "4": "Q1_GATE",
          "5": "VIN", "6": "VIN", "7": "VIN", "8": "VIN"},
         expect={"1": "S", "4": "G", "5": "D"})
    # EN tied to ANODE (always on); C14 VCAP -> ANODE (datasheet),
    # C15 22 nF ANODE -> GND at the pin
    sh.place_ic_with_decoupling(
        "U2", "aiee:LM74700QDBVRQ1", "LM74700QDBVRQ1", at=g.next(),
        pins={"1": "U2_VCAP", "2": "GND", "3": "VIN_FUSE", "4": "VIN",
              "5": "Q1_GATE", "6": "VIN_FUSE"},
        expect={"1": "VCAP", "2": "GND", "3": "EN", "4": "CATHODE",
                "5": "GATE", "6": "ANODE"},
        decoupling=[
            {"cap": "C15", "pin": "6", "rail": "VIN_FUSE", "value": "22nF 50V X7R",
             "lib_id": "aiee:CL10B223KB8NNNC"},
        ],
        caps_at=g.next())
    part(sh, g, "CC0603KRX7R9BB104", "C14", "100nF (VCAP)",
         {"1": "U2_VCAP", "2": "VIN_FUSE"})
    part(sh, g, "SMCJ28A_C693618", "D1", "SMCJ28A", {"1": "VIN", "2": "GND"})
    part(sh, g, "MA63V100M10X10", "C1", "100uF 63V polymer",
         {"1": "VIN", "2": "GND"})
    part(sh, g, "MA63V100M10X10", "C2", "100uF 63V polymer",
         {"1": "VIN", "2": "GND"})
    part(sh, g, "CL21B104KCFNNNE", "C3", "100nF 100V",
         {"1": "VIN", "2": "GND"})
    g.newrow()

    # ---- B2 TPS54360 5.3 V / 600 kHz buck --------------------------------
    sh.place_ic_with_decoupling(
        "U3", "aiee:TPS54360DDAR", "TPS54360DDAR", at=g.next(2),
        pins={"1": "BOOT", "2": "VIN", "3": "BUCK_EN", "4": "RT",
              "5": "FB", "6": "COMP", "7": "GND", "8": "SW", "9": "GND"},
        expect={"1": "BOOT", "2": "VIN", "3": "EN", "4": "RT", "5": "FB",
                "6": "COMP", "7": "GND", "8": "SW", "9": "EP"},
        decoupling=[
            {"cap": "C6", "pin": "2", "rail": "VIN", "value": "100nF 100V",
             "lib_id": "aiee:CL21B104KCFNNNE", "role": "reg_input"},
            {"cap": "C4", "pin": "2", "rail": "VIN", "value": "10uF 50V X5R",
             "lib_id": "aiee:CL31A106KBHNNNE", "role": "reg_input"},
            {"cap": "C5", "pin": "2", "rail": "VIN", "value": "10uF 50V X5R",
             "lib_id": "aiee:CL31A106KBHNNNE", "role": "reg_input"},
        ],
        caps_at=g.next(3), caps_dx=20.32)
    g.newrow()
    part(sh, g, "CC0603KRX7R9BB104", "C7", "100nF (boot)",
         {"1": "BOOT", "2": "SW"})
    part(sh, g, "SWPA5040S220MT", "L1", "22uH SWPA5040",
         {"1": "SW", "2": "5V_BUCK"})
    part(sh, g, "SS210", "D2", "SS210", {"1": "SW", "2": "GND"})
    part(sh, g, "CL31A226KAHNNNE", "C10", "22uF 25V",
         {"1": "5V_BUCK", "2": "GND"})
    part(sh, g, "CL31A226KAHNNNE", "C11", "22uF 25V",
         {"1": "5V_BUCK", "2": "GND"})
    part(sh, g, "0603WAF5602T5E", "R1", "56k 1% (FB top)",
         {"1": "5V_BUCK", "2": "FB"})
    g.newrow()
    part(sh, g, "0603WAF1002T5E", "R2", "10k 1% (FB bot)",
         {"1": "FB", "2": "GND"})
    part(sh, g, "RC0603FR-07162KL", "R3", "162k 1% (RT)",
         {"1": "RT", "2": "GND"})
    part(sh, g, "0603WAF4701T5E", "R4", "4.7k (Rc)",
         {"1": "COMP", "2": "COMP_RC"})
    part(sh, g, "CL10B473KB8NNNC", "C8", "47nF (Cc)",
         {"1": "COMP_RC", "2": "GND"})
    part(sh, g, "CL10C101JB8NNNC", "C9", "100pF C0G (Chf)",
         {"1": "COMP", "2": "GND"})
    part(sh, g, "0603WAF3303T5E", "R5", "330k 1% (UVLO top)",
         {"1": "VIN", "2": "BUCK_EN"})
    g.newrow()
    part(sh, g, "0603WAF4992T5E", "R6", "49.9k 1% (UVLO bot)",
         {"1": "BUCK_EN", "2": "GND"})

    # ---- B3 diode-OR into +5V, LDL1117 -> +3V3 ---------------------------
    part(sh, g, "SS34_C8678", "D3", "SS34", {"1": "+5V", "2": "5V_BUCK"})
    part(sh, g, "SS34_C8678", "D4", "SS34", {"1": "+5V", "2": "VBUS"})
    g.newrow()
    sh.place_ic_with_decoupling(
        "U4", "aiee:LDL1117S33R", "LDL1117S33R", at=g.next(2),
        pins={"1": "GND", "2": "+3V3", "3": "+5V", "4": "+3V3"},
        expect={"1": "GND", "2": "VOUT", "3": "VIN", "4": "VOUT"},
        decoupling=[
            {"cap": "C12", "pin": "3", "rail": "+5V", "value": "4.7uF 25V",
             "lib_id": "aiee:CL21A475KAQNNNE"},
            {"cap": "C13", "pin": "2", "rail": "+3V3", "value": "4.7uF 25V",
             "lib_id": "aiee:CL21A475KAQNNNE"},
        ],
        caps_at=g.next(2), caps_dx=20.32)
    part(sh, g, "0603WAF1001T5E", "R8", "1k", {"1": "+3V3", "2": "PWR_LED_A"})
    part(sh, g, "KT-0603R", "D5", "Red PWR LED",
         {"1": "PWR_LED_A", "2": "GND"}, expect={"1": "A", "2": "K"})
    g.newrow()
    for i, net in enumerate(("VIN", "+5V", "+3V3", "GND", "5V_BUCK"), start=1):
        part(sh, g, "RCTCTE", f"TP{i}", f"TP {net}", {"1": net})
    g.newrow()

    # ---- rails -----------------------------------------------------------
    # PWR_FLAG on every rail driven only by passive pins (J1, F1, Q1, L1,
    # D3/D4); +3V3 is driven by U4 VOUT (power_out): symbol only.
    x, y = g.next()
    rails = [("VIN_RAW", "power:VCC", True), ("VIN_FUSE", "power:VCC", True),
             ("VIN", "power:VCC", True), ("5V_BUCK", "power:VCC", True),
             ("+5V", "power:+5V", True), ("GND", "power:GND", True),
             ("+3V3", "power:+3V3", False), ("VBUS", "power:VBUS", False)]
    for i, (net, sym, flag) in enumerate(rails):
        sh.power_flag(net, at=(x, round(y + i * 12.70, 2)), sym=sym, flag=flag)

    _libs.set_lcsc(sh, LCSC)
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
                      "files": [str(sch)]}))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
