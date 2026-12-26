"""lumina-par2 ROOT sheet: stitches `power` + `data` + `drivers` + `thermal`
into PCB-0023-A_lumina-par2.kicad_sch (project name = workspace name).
Adapted from PCB-0022-A_lumina-node/kicad/gen/root.py.

SOURCE; every .kicad_sch under kicad/ and kicad/decoupling.json are BUILD
OUTPUT. Rebuild:

    $HWDE_PY PCB-0023-A_lumina-par2/kicad/gen/root.py

Rails (V+, VIN, +5V, GND) are global power symbols; sheet pins carry
DIN_RAW / DOUT_RAW (power <-> data), PWM1..PWM4 (data -> drivers) and
EN_DRV (thermal -> drivers), joined on the root by labels.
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
import drivers_sheet  # noqa: E402
import thermal_sheet  # noqa: E402

PROJECT = BOARD.name
SHEETS = ("power", "data", "drivers", "thermal")
PWM = ["PWM1", "PWM2", "PWM3", "PWM4"]


def build() -> schlib.Project:
    root = schlib.Sheet(
        PROJECT,
        title="PCB-0023-A lumina-par2: 4-ch LM3409 CC driver, WS2814C data, NTC cut-off",
        paper="A4", date="2026-12-10", company="ai-ee")
    proj = schlib.Project(root)
    proj.add_sheet(power_sheet.build(), at=(50.80, 50.80),
                   size=(50.80, 38.10), nets=["DIN_RAW", "DOUT_RAW"])
    proj.add_sheet(data_sheet.build(), at=(127.00, 50.80),
                   size=(50.80, 63.50), nets=["DIN_RAW", "DOUT_RAW"] + PWM)
    proj.add_sheet(drivers_sheet.build(), at=(203.20, 50.80),
                   size=(50.80, 63.50), nets=PWM + ["EN_DRV"])
    proj.add_sheet(thermal_sheet.build(), at=(127.00, 139.70),
                   size=(50.80, 38.10), nets=["EN_DRV"])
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


def main(argv=None) -> int:
    out_dir = Path(argv[0]) if argv else HERE.parents[1]
    try:
        proj = build()
        sch = proj.save(out_dir, decoupling=out_dir / "decoupling.json")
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
