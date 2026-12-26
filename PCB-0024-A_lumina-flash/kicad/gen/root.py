"""lumina-flash ROOT sheet: stitches power + data + charger + pulse + guards
into PCB-0024-A_lumina-flash.kicad_sch (project name = workspace name).
Adapted from PCB-0023-A_lumina-par2/kicad/gen/root.py.

SOURCE; every .kicad_sch under kicad/ and kicad/decoupling.json are BUILD
OUTPUT. Rebuild:

    $HWDE_PY PCB-0024-A_lumina-flash/kicad/gen/root.py

Rails (V+, VIN, BANK, +12V, +5V, GND) are global power symbols; sheet pins
carry the signal nets between sheets, joined on the root by labels.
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
import power_sheet  # noqa: E402
import data_sheet  # noqa: E402
import charger_sheet  # noqa: E402
import pulse_sheet  # noqa: E402
import guards_sheet  # noqa: E402

PROJECT = BOARD.name
SHEETS = ("power", "data", "charger", "pulse", "guards")


def build() -> schlib.Project:
    root = schlib.Sheet(
        PROJECT,
        title="PCB-0024-A lumina-flash: 14 A pulsed LED strobe, 60 mF bank, WS2814 data",
        paper="A4", date="2026-12-10", company="ai-ee")
    proj = schlib.Project(root)
    proj.add_sheet(power_sheet.build(), at=(50.80, 50.80),
                   size=(50.80, 38.10),
                   nets=["DIN_RAW", "DOUT_RAW", "BLEED_HOLD"])
    proj.add_sheet(data_sheet.build(), at=(127.00, 50.80),
                   size=(50.80, 76.20),
                   nets=["DIN_RAW", "DOUT_RAW", "DIN_BUF", "FIRE", "PULSE",
                         "RUN", "NTC_E", "NTC_B", "PWM_REF"])
    proj.add_sheet(charger_sheet.build(), at=(50.80, 139.70),
                   size=(50.80, 50.80),
                   nets=["BLEED_HOLD", "LED_ABSENT", "CHG_EN", "BANK_DIV"])
    proj.add_sheet(pulse_sheet.build(), at=(203.20, 50.80),
                   size=(50.80, 38.10), nets=["PWM_REF", "RUN", "NTC_E"])
    proj.add_sheet(guards_sheet.build(), at=(127.00, 139.70),
                   size=(50.80, 76.20),
                   nets=["DIN_BUF", "FIRE", "PULSE", "RUN", "NTC_E", "NTC_B",
                         "LED_ABSENT", "CHG_EN", "BANK_DIV"])
    return proj


def _strip_klc_private(path: Path) -> int:
    """Drop `(property private "KLC_..." ...)` blocks that kicad-sch-api
    mis-serialises from stock KiCad symbols (PCB-0015 root.py)."""
    text = path.read_text(encoding="utf-8")
    needle = '(property private "KLC_'
    out, i, n = [], 0, 0
    while True:
        j = text.find(needle, i)
        if j < 0:
            out.append(text[i:])
            break
        out.append(text[i:j])
        depth, k = 0, j
        while k < len(text):
            if text[k] == "(":
                depth += 1
            elif text[k] == ")":
                depth -= 1
                if depth == 0:
                    k += 1
                    break
            k += 1
        i, n = k, n + 1
    if n:
        path.write_text("".join(out), encoding="utf-8")
    return n


# sheet-local decoupling rails: the netlist names them /<sheet>/<net>
LOCAL_RAILS = {"WS_VDD": "/data/WS_VDD"}

# U10's VCC bypass returns to CSN and C49 times COFF: neither is a rail-to-GND
# cap the sheets can declare with dec(), so their distance limits go in here
PIN_CAPS = [
    {"cap": "C48", "ic": "U10", "pin": "9", "rail": "/charger/VCC10",
     "gnd": "/charger/CSN", "value": "1uF (VCC, ref. to CSN)", "max_dist_mm": 3.0},
    {"cap": "C49", "ic": "U10", "pin": "4", "rail": "/charger/COFF",
     "value": "470pF C0G (COFF)", "max_dist_mm": 8.0},
]


def _local_rails(path: Path) -> None:
    d = json.loads(path.read_text(encoding="utf-8"))
    items = d if isinstance(d, list) else next(
        v for v in d.values() if isinstance(v, list))
    for a in items:
        if isinstance(a, dict) and a.get("rail") in LOCAL_RAILS:
            a["rail"] = LOCAL_RAILS[a["rail"]]
    items.extend(dict(a) for a in PIN_CAPS)
    path.write_text(json.dumps(d, indent=1) + "\n", encoding="utf-8")


def main(argv=None) -> int:
    out_dir = Path(argv[0]) if argv else HERE.parents[1]
    try:
        proj = build()
        sch = proj.save(out_dir, decoupling=out_dir / "decoupling.json")
        _local_rails(out_dir / "decoupling.json")
        stripped = sum(_strip_klc_private(p) for p in
                       [sch] + [out_dir / f"{s}.kicad_sch" for s in SHEETS])
    except Exception as exc:  # noqa: BLE001
        print(json.dumps({"script": "gen.root", "status": "error",
                          "error": f"{type(exc).__name__}: {exc}"}))
        return 2
    print(json.dumps({"script": "gen.root", "status": "pass",
                      "root": str(sch),
                      "decoupling_associations": len(proj.decoupling),
                      "klc_private_properties_stripped": stripped}))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
