"""Register the symbol libraries the generators use with kicad-sch-api's
global cache (it never reads kicad/sym-lib-table): the board's pulled lib
plus KiCad's stock power, Connector, Connector_Generic and Jumper libs. Also
puts the pcb-flow scripts on sys.path, offers a grid placer, and maps every
aiee symbol to its LCSC code (parts/parts.json) so each placed part carries
its LCSC field. Adapted from PCB-0022-A_lumina-node/kicad/gen/_libs.py."""
from __future__ import annotations

import os
import sys
from pathlib import Path

MODULE = Path(os.environ.get("HWDE_MODULE", Path.home() / "modules" / "pcb-flow"))
for p in (MODULE / "scripts", MODULE / "scripts" / "lib"):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

import kicad_sch_api as ksa  # noqa: E402

# aiee symbol name -> LCSC (parts/parts.json)
LIB_LCSC = {
    "KF128-5.08-3P": "C474953", "0451003.MRL": "C13982",
    "SS56_C14651": "C14651", "SMBJ30A_C113998": "C113998",
    "RVT63V47M6X8": "C47023121", "FS32X225K101EGG": "C153036",
    "CL21B104KCFNNNE": "C28233", "LMR16006XDDCR": "C87080",
    "CL31B105KCHNNNE": "C13832", "SWPA6045S470MT": "C36414",
    "SS210": "C14996", "CL31A226KAHNNNE": "C12891",
    "0603WAF1003T5E": "C25803", "0603WAF9101T5E": "C23260",
    "0603WAF5602T5E": "C23206", "KT-0603R": "C2286",
    "0603WAF1001T5E": "C21190", "CC0603KRX7R9BB104": "C14663",
    "SN74LVC2G17DBVR": "C10429", "WS2814C": "C22371810",
    "0603WAF1000T5E": "C22775", "0603WAF1002T5E": "C25804",
    "0603WAF220JT5E": "C23345", "SN65HVD3082EDR": "C6912",
    "0603WAF1200T5E": "C22787", "MTP125-1102S1": "C358684",
    "LM3409HVMYX_NOPB": "C529298", "FDN5618P": "C400792",
    "DMN6075S-7": "C155242", "1206W4F100KT5E": "C17928",
    "CL10A105KB8NNNC": "C15849", "0603B471K500NT": "C1620",
    "0603WAF1502T5E": "C22809", "1N4148WST4": "C2128",
    "0603WAF1203T5E": "C25808", "0603WAF3902T5E": "C23153",
    "B8B-XH-A": "C157972", "LM2903DR2G": "C57474",
    "NCP18XH103F03RB": "C13564", "B2B-XH-A": "C158012",
    "0603WAF2202T5E": "C31850", "0603WAF4702T5E": "C25819",
    "0603WAF1004T5E": "C22935", "0603WAF4703T5E": "C23178",
    # fix loop (review W1/W2/W4/W5)
    "0603CG680J500NT": "C1680", "0603WAF5104T5E": "C13320",
    "0603WAF3901T5E": "C23018", "0603WAF100JT5E": "C22859",
    "CC0603KRX7R0BB223": "C313105", "0603WAF3300T5E": "C23138",
    "25121WF1001T4E": "C54315", "BZT52C5V6_C173406": "C173406",
    # P8 first-spin fixes (DIGITAL-2/4, POWER-2/4, THERMAL-1/3)
    "0603WAF5601T5E": "C23189", "0603WAF7503T5E": "C23240",
    "0603CG101J500NT": "C1635", "0603WAF3002T5E": "C22984",
    "0451004.MRL": "C27515",
    # P9 review B-1 (DATA-out chain)
    "JK-NSMD005_60V": "C2830235", "SMF5.0A_C193402": "C193402",
    "25121WF330JT4E": "C53728",
}
# stock symbols with no LCSC part (decision recorded in state.json)
TP_LIB = "Connector:TestPoint"
TP_FP = "TestPoint:TestPoint_Pad_D1.5mm"


def _stock_symbol_dir() -> Path:
    for var in ("KICAD10_SYMBOL_DIR", "KICAD9_SYMBOL_DIR", "KICAD_SYMBOL_DIR"):
        if os.environ.get(var) and Path(os.environ[var]).is_dir():
            return Path(os.environ[var])
    return Path("/usr/share/kicad/symbols")


def register(board: Path) -> None:
    cache = ksa.get_symbol_cache()
    cache.add_library_path(board / "lib" / "aiee.kicad_sym")
    stock = _stock_symbol_dir()
    for lib in ("power", "Connector", "Connector_Generic", "Jumper"):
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


_LCSC: dict = {}


def part(sh, grid, lib, ref, value, pins, expect=None, span=1, at=None,
         footprint=None):
    """Place aiee:<lib> at the next grid cell (or `at`) and wire `pins`."""
    lib_id = lib if ":" in lib else f"aiee:{lib}"
    sh.add_component(lib_id, ref, value, at=at or grid.next(span),
                     expect=expect, footprint=footprint)
    sh.wire_pins(ref, pins)
    name = lib_id.split(":", 1)[1]
    if lib_id.startswith("aiee:"):
        _LCSC.setdefault(id(sh), {})[ref] = LIB_LCSC[name]


def ic(sh, grid, lib, ref, value, pins, expect=None, decoupling=None,
       span=2, caps_span=2):
    """place_ic_with_decoupling + LCSC on the IC and its caps."""
    caps_at = grid.next(caps_span) if decoupling else None
    at = grid.next(span)
    sh.place_ic_with_decoupling(ref, f"aiee:{lib}", value, at=at, pins=pins,
                                expect=expect, decoupling=decoupling,
                                caps_at=caps_at, caps_dx=20.32)
    d = _LCSC.setdefault(id(sh), {})
    d[ref] = LIB_LCSC[lib]
    for ent in decoupling or []:
        d[ent["cap"]] = LIB_LCSC[ent["lib_id"].split(":", 1)[1]]


def testpoint(sh, grid, ref, net):
    sh.add_component(TP_LIB, ref, f"TP {net}", at=grid.next(),
                     footprint=TP_FP)
    sh.wire_pins(ref, {"1": net})


def apply_lcsc(sh) -> None:
    for ref, code in _LCSC.get(id(sh), {}).items():
        # every unit of a multi-unit part (LM2903 units 1+2) carries the
        # field, else BOM tools reading another unit drop it (review W3)
        units = getattr(sh, "_units", {}).get(ref)
        comps = [cu for cu, _ in units.values()] if units else \
            [sh.sch.components.get(ref)]
        for c in comps:
            c.set_property("LCSC", code)
            # the pulled symbol's own "LCSC Part" must not disagree
            c.set_property("LCSC Part", code)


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
