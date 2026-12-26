"""Register the symbol libraries the generators use with kicad-sch-api's
global cache (it never reads kicad/sym-lib-table): the board's pulled lib
plus KiCad's stock power, Connector_Generic and Jumper libs. Also puts the
pcb-flow scripts on sys.path and offers a grid placer for the sheets."""
from __future__ import annotations

import os
import sys
from pathlib import Path

MODULE = Path(os.environ.get("HWDE_MODULE", Path.home() / "modules" / "pcb-flow"))
for p in (MODULE / "scripts", MODULE / "scripts" / "lib"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import kicad_sch_api as ksa  # noqa: E402


def _stock_symbol_dir() -> Path:
    for var in ("KICAD10_SYMBOL_DIR", "KICAD9_SYMBOL_DIR", "KICAD_SYMBOL_DIR"):
        if os.environ.get(var) and Path(os.environ[var]).is_dir():
            return Path(os.environ[var])
    return Path("/usr/share/kicad/symbols")


def register(board: Path) -> None:
    cache = ksa.get_symbol_cache()
    cache.add_library_path(board / "lib" / "aiee.kicad_sym")
    stock = _stock_symbol_dir()
    for lib in ("power", "Connector_Generic", "Jumper"):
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


def part(sh, grid, lib, ref, value, pins, expect=None, span=1, at=None):
    """Place aiee:<lib> at the next grid cell (or `at`) and wire `pins`."""
    lib_id = lib if ":" in lib else f"aiee:{lib}"
    sh.add_component(lib_id, ref, value, at=at or grid.next(span),
                     expect=expect)
    sh.wire_pins(ref, pins)


def set_lcsc(sh, lcsc: dict) -> None:
    for ref, code in lcsc.items():
        c = sh.sch.components.get(ref)
        c.set_property("LCSC", code)
        # the pulled symbol's own "LCSC Part" must not disagree with the BOM
        c.set_property("LCSC Part", code)
