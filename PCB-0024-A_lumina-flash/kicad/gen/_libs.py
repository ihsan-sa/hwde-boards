"""Register the symbol libraries the generators use with kicad-sch-api's
global cache (it never reads kicad/sym-lib-table): the board's pulled lib
plus KiCad's stock power, Connector, Connector_Generic, Jumper and Device
libs. Also puts the pcb-flow scripts on sys.path and offers a grid placer.
Every aiee symbol carries its own Footprint and "LCSC Part" field (P3 pull);
schlib copies both onto the placed part, `fields=` overrides one (C7/C8).
Pattern copied from PCB-0023-A_lumina-par2/kicad/gen/_libs.py (no import
across workspaces)."""
from __future__ import annotations

import os
import sys
from pathlib import Path

MODULE = Path(os.environ.get("HWDE_MODULE", Path.home() / "modules" / "pcb-flow"))
for p in (MODULE / "scripts", MODULE / "scripts" / "lib"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import kicad_sch_api as ksa  # noqa: E402

# stock symbols with no LCSC part (decision recorded in state.json, P4)
TP_LIB = "Connector:TestPoint"
TP_FP = "TestPoint:TestPoint_Pad_D1.5mm"
K_A = {"1": "K", "2": "A"}
DEC = "aiee:CC0603KRX7R9BB104"          # 100 nF 50 V X7R 0603


def _stock_symbol_dir() -> Path:
    for var in ("KICAD10_SYMBOL_DIR", "KICAD9_SYMBOL_DIR", "KICAD_SYMBOL_DIR"):
        if os.environ.get(var) and Path(os.environ[var]).is_dir():
            return Path(os.environ[var])
    return Path("/usr/share/kicad/symbols")


def register(board: Path) -> None:
    cache = ksa.get_symbol_cache()
    cache.add_library_path(board / "lib" / "aiee.kicad_sym")
    stock = _stock_symbol_dir()
    for lib in ("power", "Connector", "Connector_Generic", "Jumper", "Device"):
        cache.add_library_path(stock / f"{lib}.kicad_sym")


class Grid:
    """Hand out free placement cells (1.27 mm grid) row by row."""

    def __init__(self, x0=50.80, y0=50.80, dx=50.80, dy=45.72, cols=6):
        self.x0, self.y0, self.dx, self.dy, self.cols = x0, y0, dx, dy, cols
        self.i = 0

    def next(self, span: int = 1):
        if self.i % self.cols + span > self.cols:
            self.i += self.cols - self.i % self.cols
        r, c = divmod(self.i, self.cols)
        self.i += span
        return (round(self.x0 + c * self.dx, 2), round(self.y0 + r * self.dy, 2))

    def newrow(self):
        if self.i % self.cols:
            self.i += self.cols - self.i % self.cols


def part(sh, grid, lib, ref, value, pins, expect=None, span=1, at=None,
         footprint=None, fields=None):
    """Place aiee:<lib> at the next grid cell (or `at`) and wire `pins`."""
    lib_id = lib if ":" in lib else f"aiee:{lib}"
    sh.add_component(lib_id, ref, value, at=at or grid.next(span),
                     expect=expect, footprint=footprint, fields=fields)
    sh.wire_pins(ref, pins)


def ic(sh, grid, lib, ref, value, pins, expect=None, decoupling=None,
       span=2, caps_span=2):
    """place_ic_with_decoupling on the next free cells."""
    caps_at = grid.next(caps_span) if decoupling else None
    at = grid.next(span)
    sh.place_ic_with_decoupling(ref, f"aiee:{lib}", value, at=at, pins=pins,
                                expect=expect, decoupling=decoupling,
                                caps_at=caps_at, caps_dx=20.32)


def dec(cap, pin, rail, value="100nF", lib_id=DEC, role=None):
    d = {"cap": cap, "pin": pin, "rail": rail, "value": value, "lib_id": lib_id}
    if role:
        d["role"] = role
    return d


def testpoint(sh, grid, ref, net, label=None):
    sh.add_component(TP_LIB, ref, f"TP {label or net}", at=grid.next(),
                     footprint=TP_FP)
    sh.wire_pins(ref, {"1": net})


def hier(sh, grid, nets, shape="passive"):
    """Hierarchical pins in a column, 7.62 mm apart, new cell per 6."""
    for k in range(0, len(nets), 6):
        x, y = grid.next()
        for i, net in enumerate(nets[k:k + 6]):
            sh.hier_pin(net, shape=shape, at=(x, round(y + i * 7.62, 2)))


def rails(sh, grid, items):
    """items: (net, power symbol, PWR_FLAG?)"""
    x, y = grid.next()
    for i, (net, sym, flag) in enumerate(items):
        sh.power_flag(net, at=(x, round(y + i * 12.70, 2)), sym=sym, flag=flag)


def note(sh, grid, text, span=3):
    x, y = grid.next(span)
    sh.sch.add_text(text, position=(x, y))


def run(name, build, argv):
    import json
    out_dir = Path(argv[0]) if argv else Path(__file__).resolve().parents[1]
    try:
        sh = build()
        sch = sh.save(out_dir, project=False)
    except Exception as exc:  # noqa: BLE001
        print(json.dumps({"script": f"gen.{name}", "status": "error",
                          "error": f"{type(exc).__name__}: {exc}"}))
        return 2
    print(json.dumps({"script": f"gen.{name}", "status": "pass",
                      "files": [str(sch)]}))
    return 0
