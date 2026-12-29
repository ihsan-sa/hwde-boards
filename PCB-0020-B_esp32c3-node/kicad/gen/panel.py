#!/usr/bin/env python3
"""panel.py - the frame JLCPCB builds this board in, made from kicad/PCB-0020-B_esp32c3-node.kicad_pcb.

JLC sells U1 (the WiFi module) and U5 (the BME280 sensor) for Standard assembly only. Standard
needs a panel of at least 70 x 70 mm with 5 mm rails and fiducials, and the board is 36.8 x 44 mm.
(jlcpcb.com/capabilities/pcb-assembly-capabilities, read 2026-12-29)

  - one board in a 70 x 70 mm frame, so five panels make five boards
  - 2 mm slots, and a pocket over the antenna, which stands 5.4 mm past the board's top edge
  - four 5 mm tabs with mouse bites: two on top, one on each side. None at the bottom, where the
    USB socket, the battery connector, C14 and U5 are
  - three 1 mm fiducials and four 2 mm tooling holes on the frame, nothing else

The board isn't moved, refilled or redrawn: its text is copied as it is, and only the outline and the
paths of the 3D models change. So the panel's copper is the board's copper, and fab/BOM.csv and fab/CPL.csv fit both.

  kicad/gen/panel.py
    writes fab/panel/: the panel's KiCad files, Gerbers and zip, BOM.csv, CPL.csv, drc.json, dfm.json,
    and panel.json with every check below. Rerun it after any change to the board.

Run it with pcb-flow's python (needs shapely): eval "$(pcb-flow env)"; $HWDE_PY kicad/gen/panel.py
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import uuid
from collections import Counter
from pathlib import Path

from shapely.geometry import LineString, Point, Polygon, box
from shapely.ops import polygonize, unary_union

ROOT = Path(__file__).resolve().parents[2]
NAME = "PCB-0020-B_esp32c3-node"
SRC = ROOT / "kicad" / f"{NAME}.kicad_pcb"
OUT = ROOT / "fab" / "panel"
PANEL = OUT / f"{NAME}-panel.kicad_pcb"

# All in the board file's own millimetres. The board is (100, 100) to (136.8, 144).
FRAME = (83.4, 82.0, 153.4, 152.0)
MIN_SIDE, MAX_SIDE = 70.0, 250.0  # JLC, Standard assembly
RAIL = 5.0                        # JLC: the least rail on two opposite sides
SLOT = 2.0                        # JLC: 1.6 or 2 mm between board and frame
CUTTER = 0.8                      # radius left in a slot's inside corners
POCKET = (103.1, 92.6, 120.9, 98.0)  # room for the antenna, joined to the top slot
TABS = [("top", 122.0, 127.0), ("top", 128.5, 133.5), ("right", 112.4, 117.4), ("left", 118.6, 123.6)]
BITE_D, BITE_GAP, BITES = 0.5, 0.25, 6  # JLC: holes 0.5 to 0.8 mm, 0.2 to 0.3 mm apart. Six stay 0.5 mm from the slots
BITE_RULE = """
# JLCPCB asks for 0.2 to 0.3 mm between mouse bites (jlcpcb.com/capabilities/pcb-capabilities), so the
# 0.5 mm between other holes doesn't hold between two of them
(rule "mouse_bites"
	(constraint hole_to_hole (min 0.2mm))
	(condition "A.memberOfFootprint('MB*') && B.memberOfFootprint('MB*')")
)
"""
FIDUCIALS = [(89.4, 94.0), (89.4, 140.0), (147.4, 94.0)]  # three corners of four, so a turned panel shows
FID_D, FID_MASK = 1.0, 2.0
TOOLING = [(87.25, 85.85), (149.55, 85.85), (87.25, 148.15), (149.55, 148.15)]  # 3.85 mm from both edges
TOOL_D = 2.0
CHIP_CLEAR = 2.0                  # a ceramic part this near a tab can crack when the board is cut out
PAD_CLEAR = 0.9                   # J4's empty holes stand 1.0 mm from the left tab
ROUTER = 1.0                      # what stands past the board's edge keeps this from the frame


def top_items(text: str) -> list[tuple[str, int, int]]:
    """(keyword, start, end) of each child of the root (kicad_pcb ...)."""
    out, depth, start = [], 0, 0
    for m in re.finditer(r'"(?:[^"\\]|\\.)*"|[()]', text):
        if m[0] == "(":
            depth += 1
            if depth == 2:
                start = m.start()
        elif m[0] == ")":
            if depth == 2:
                out.append((re.match(r"\((\S+)", text[start:start + 60])[1], start, m.end()))
            depth -= 1
    return out


def arc(a, m, b, steps=12) -> list:
    """Points from a to b along the circle through a, m and b."""
    (ax, ay), (bx, by), (cx, cy) = a, m, b
    d = 2 * (ax * (by - cy) + bx * (cy - ay) + cx * (ay - by))
    ux = ((ax**2 + ay**2) * (by - cy) + (bx**2 + by**2) * (cy - ay) + (cx**2 + cy**2) * (ay - by)) / d
    uy = ((ax**2 + ay**2) * (cx - bx) + (bx**2 + by**2) * (ax - cx) + (cx**2 + cy**2) * (bx - ax)) / d
    t0, t1 = math.atan2(ay - uy, ax - ux), math.atan2(cy - uy, cx - ux)
    span = (t1 - t0 + math.pi) % (2 * math.pi) - math.pi  # corners turn less than half a circle
    r = math.hypot(ax - ux, ay - uy)
    return [a, *((ux + r * math.cos(t0 + span * i / steps), uy + r * math.sin(t0 + span * i / steps))
                 for i in range(1, steps)), b]


def outline(items: list[str]) -> tuple[Polygon, list]:
    """The board as one shape, and its rounded corners as (start, mid, end)."""
    segs, arcs, snap = [], [], lambda p: (round(p[0], 4), round(p[1], 4))
    for it in items:
        p = {k: snap((float(x), float(y))) for k, x, y in re.findall(r"\((start|mid|end) (-?[\d.]+) (-?[\d.]+)\)", it)}
        if it.startswith("(gr_line"):
            segs.append(LineString([p["start"], p["end"]]))
        elif it.startswith("(gr_arc"):
            arcs.append((p["start"], p["mid"], p["end"]))
            segs.append(LineString([snap(q) for q in arc(*arcs[-1])]))
        else:
            sys.exit(f"panel: the outline has a {it[:12]}: teach outline()")
    polys = list(polygonize(unary_union(segs)))
    if len(polys) != 1:
        sys.exit(f"panel: the outline makes {len(polys)} shapes")
    return polys[0], arcs


def uid(key: str) -> str:
    return str(uuid.uuid5(uuid.NAMESPACE_OID, f"{NAME}:{key}"))


def footprint(ref: str, kind: str, x: float, y: float, pad: str) -> str:
    def field(name, val, dy):
        return (f'(property "{name}" "{val}" (at 0 {dy} 0) (layer "F.Fab") (hide yes) (uuid "{uid(ref + name)}")\n'
                f"\t\t\t(effects (font (size 0.8 0.8) (thickness 0.12))))")
    return (f'(footprint "panel:{kind}"\n\t\t(layer "F.Cu")\n\t\t(uuid "{uid(ref)}")\n\t\t(at {x:.4f} {y:.4f})\n'
            f'\t\t{field("Reference", ref, -2)}\n\t\t{field("Value", kind, 2)}\n'
            f"\t\t(attr board_only exclude_from_pos_files exclude_from_bom)\n\t\t{pad}\n\t)")


def hole(ref: str, x: float, y: float, d: float) -> str:
    return footprint(ref, f"NPTH_{d}mm", x, y, f'(pad "" np_thru_hole circle (at 0 0) (size {d} {d}) (drill {d}) '
                     f'(layers "*.Cu" "*.Mask") (uuid "{uid(ref + "pad")}"))')


def fiducial(ref: str, x: float, y: float) -> str:
    return footprint(ref, "Fiducial_1mm", x, y, f'(pad "1" smd circle (at 0 0) (size {FID_D} {FID_D}) (layers "F.Cu" "F.Mask") '
                     f'(solder_mask_margin {(FID_MASK - FID_D) / 2}) (clearance {(FID_MASK - FID_D) / 2}) (uuid "{uid(ref + "pad")}"))')


def tab_box(side: str, a: float, b: float, board) -> tuple[Polygon, LineString]:
    x0, y0, x1, y1 = board
    return {"top": (box(a, y0 - SLOT, b, y0), LineString([(a, y0), (b, y0)])),
            "right": (box(x1, a, x1 + SLOT, b), LineString([(x1, a), (x1, b)])),
            "left": (box(x0 - SLOT, a, x0, b), LineString([(x0, a), (x0, b)]))}[side]


def draw(shape: Polygon, arcs: list) -> list[str]:
    """The panel's outline: straight lines, with the board's own corners put back as the arcs they were."""
    def on(q):
        return next((k for k, (a, _, b) in enumerate(arcs) if box(*LineString([a, b]).bounds).distance(Point(q)) < 0.004
                     and min(math.dist(q, p) for p in fine[k]) < 0.12), None)

    fine = [arc(*c, steps=24) for c in arcs]
    out = []

    def put(kind, pts, key):
        out.append(f"({kind} " + " ".join(f"({n} {x} {y})" for n, (x, y) in pts) + f' (stroke (width 0.05) (type default)) '
                   f'(layer "Edge.Cuts") (uuid "{uid(key)}"))')

    for r, ring in enumerate([shape.exterior, *shape.interiors]):
        c = [(round(x, 4), round(y, 4)) for x, y in ring.simplify(0.0005).coords][:-1]
        tag = [on(q) for q in c]
        first = next(i for i in range(len(c)) if tag[i] is None or tag[i] != tag[i - 1])
        c, tag = c[first:] + c[:first], tag[first:] + tag[:first]
        path = []  # a point, or the number of an arc and the end it is met at
        for q, k in zip(c, tag):
            if k is None:
                path.append((q, None))
            elif not path or path[-1][1] != k:
                a, _, b = arcs[k]
                a, b = (a, b) if math.dist(q, a) < math.dist(q, b) else (b, a)
                path += [(a, k), (b, k)]
        for i, ((a, ka), (b, kb)) in enumerate(zip(path, path[1:] + path[:1])):
            if ka is not None and ka == kb:
                put("gr_arc", [("start", arcs[ka][0]), ("mid", arcs[ka][1]), ("end", arcs[ka][2])], f"edge{r}.{i}")
            elif a != b:
                put("gr_line", [("start", a), ("end", b)], f"edge{r}.{i}")
    return out


def parts(text: str, items) -> list[dict]:
    """Each footprint's designator, its pads as shapes, and the room it takes: pads, body and courtyard."""
    out = []
    for kw, s, e in items:
        if kw != "footprint":
            continue
        it = text[s:e]
        at = re.search(r"\n\t\t\(at (-?[\d.]+) (-?[\d.]+)(?: (-?[\d.]+))?\)", it)
        x, y, t = float(at[1]), float(at[2]), math.radians(float(at[3] or 0))
        world = lambda px, py: (x + px * math.cos(t) + py * math.sin(t), y - px * math.sin(t) + py * math.cos(t))
        pads = []
        for m in re.finditer(r'\(pad "[^"]*" \S+ \S+\s*\(at (-?[\d.]+) (-?[\d.]+)[^)]*\)\s*\(size ([\d.]+) ([\d.]+)', it):
            px, py, w, h = map(float, m.groups())
            pads.append(Polygon([world(px + i * w / 2, py + j * h / 2) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]))
        body = [world(float(a), float(b)) for m in re.finditer(r'\((?:fp_line|fp_rect|fp_poly|fp_arc)(.*?)\(layer "([^"]+)"\)', it, re.S)
               if m[2] in ("F.Fab", "F.CrtYd") for a, b in re.findall(r"\((?:start|end|xy|mid) (-?[\d.]+) (-?[\d.]+)\)", m[1])]
        ref = re.search(r'\(property "Reference" "([^"]*)"', it)[1]
        shapes = pads + ([box(*LineString(body).bounds)] if len(body) > 1 else [])
        out.append({"ref": ref, "pads": pads, "room": unary_union(shapes)})
    return out


def build() -> tuple[list[dict], dict]:
    text = SRC.read_text(encoding="utf-8")
    items = top_items(text)
    edge = [(s, e) for kw, s, e in items if kw.startswith("gr_") and '(layer "Edge.Cuts")' in text[s:e]]
    board, corners = outline([text[s:e] for s, e in edge])
    bounds = tuple(round(v, 3) for v in board.bounds)
    tabs = [tab_box(*t, bounds) for t in TABS]
    # what the cutter removes: a slot all round the board and the pocket, without the tabs
    void = unary_union([box(bounds[0] - SLOT, bounds[1] - SLOT, bounds[2] + SLOT, bounds[3] + SLOT), box(*POCKET)])
    void = void.difference(unary_union([board, *(t for t, _ in tabs)]))
    void = void.buffer(-CUTTER, quad_segs=16).buffer(CUTTER, quad_segs=16)
    frame = box(*FRAME)
    panel = frame.difference(void)
    extra = draw(panel, corners) if panel.geom_type == "Polygon" else sys.exit("panel: frame and board are not one piece")
    extra += [fiducial(f"FIDP{i}", *p) for i, p in enumerate(FIDUCIALS, 1)]
    extra += [hole(f"TH{i}", *p, TOOL_D) for i, p in enumerate(TOOLING, 1)]
    bites = []
    for _, line in tabs:
        pitch = BITE_D + BITE_GAP
        first = (line.length - (BITES - 1) * pitch) / 2
        bites += [line.interpolate(first + k * pitch) for k in range(BITES)]
    extra += [hole(f"MB{i}", round(p.x, 4), round(p.y, 4), BITE_D) for i, p in enumerate(bites, 1)]

    kept, last = [], 0
    for s, e in edge:
        kept.append(text[last:s])
        last = e
    kept.append(text[last:])
    body = "".join(kept).rstrip()
    if not body.endswith(")"):
        sys.exit("panel: the board file doesn't end where it should")
    body = body.replace('"${KIPRJMOD}/../lib/', '"${KIPRJMOD}/../../lib/')  # the 3D models, from one folder further down
    OUT.mkdir(parents=True, exist_ok=True)
    PANEL.write_text(body[:-1].rstrip() + "\n\t" + "\n\t".join(extra) + "\n)\n", encoding="utf-8")
    # the board's net classes and rules hold on the panel too
    shutil.copy(SRC.with_suffix(".kicad_pro"), PANEL.with_suffix(".kicad_pro"))
    rules = SRC.with_suffix(".kicad_dru").read_text(encoding="utf-8")
    PANEL.with_suffix(".kicad_dru").write_text(rules.rstrip() + "\n" + BITE_RULE, encoding="utf-8")
    for f in ("BOM.csv", "CPL.csv"):
        shutil.copy(ROOT / "fab" / f, OUT / f)

    res = []

    def add(what, ok, **kw):
        res.append({"check": what, "ok": bool(ok), **kw})

    w, h = FRAME[2] - FRAME[0], FRAME[3] - FRAME[1]
    add("size", MIN_SIDE <= round(min(w, h), 3) and max(w, h) <= MAX_SIDE, mm=[round(w, 2), round(h, 2)])
    bars = {"left": bounds[0] - SLOT - FRAME[0], "right": FRAME[2] - bounds[2] - SLOT, "bottom": FRAME[3] - bounds[3] - SLOT,
            "top, over the antenna": POCKET[1] - FRAME[1]}
    add("rails", min(bars.values()) >= RAIL, mm={k: round(v, 2) for k, v in bars.items()})
    joint = panel.difference(board).buffer(-0.01)
    add("frame_is_one_piece", joint.geom_type == "Polygon", pieces=getattr(joint, "geoms", [joint]).__len__())
    ps, frame_only = parts(text, items), panel.difference(board)
    fitted = placed()
    past = {p["ref"]: round(p["room"].difference(board).distance(frame_only), 2) for p in ps
            if p["room"].difference(board.buffer(0.01)).area > 0.01}
    add("only_the_antenna_stands_past_the_edge_and_clears_the_frame", list(past) == ["U1"] and past["U1"] >= ROUTER, mm=past, least_mm=ROUTER)
    chips, pads = {}, {}
    for p in ps:
        d = min((line.distance(q) for q in p["pads"] for _, line in tabs), default=99)
        if p["ref"] in fitted and re.match(r"C\d", p["ref"]):
            chips[p["ref"]] = round(d, 2)
        pads[p["ref"]] = round(d, 2)
    near = lambda m, n=4: dict(sorted(m.items(), key=lambda kv: kv[1])[:n])
    add("ceramic_capacitors_clear_the_tabs", min(chips.values()) >= CHIP_CLEAR, least_mm=CHIP_CLEAR, nearest_mm=near(chips))
    add("every_pad_clears_the_tabs", min(pads.values()) >= PAD_CLEAR, least_mm=PAD_CLEAR, nearest_mm=near(pads))
    marks = [Point(p).buffer(FID_MASK / 2) for p in FIDUCIALS]
    add("fiducials_3.35_mm_in", all(m.within(frame.buffer(-3.35)) and m.distance(void) >= 1 for m in marks),
        from_corner_mm=[[round(min(x - FRAME[0], FRAME[2] - x), 2), round(min(y - FRAME[1], FRAME[3] - y), 2)] for x, y in FIDUCIALS])
    gap = min(p.distance(void) for p in bites) - BITE_D / 2
    add("bites_keep_0.5_mm_from_the_slots", gap >= 0.5, holes=len(bites), drill_mm=BITE_D, gap_mm=BITE_GAP, nearest_mm=round(gap, 2))
    tabs_out = {}
    for side, a, b in TABS:
        lo, hi = ("x0", "x1") if side == "top" else ("y0", "y1")
        tabs_out.setdefault(side, []).append({lo: a, hi: b, "mouse_bites": True})
    shape = {"boards": 1, "width_mm": round(w, 2), "height_mm": round(h, 2), "rail_mm": {k.split(",")[0]: round(v, 2) for k, v in bars.items()},
             "slot_mm": SLOT, "tabs": tabs_out, "fiducials": FIDUCIALS, "tooling_holes": TOOLING}
    return res, shape


def placed() -> set[str]:
    with (ROOT / "fab" / "CPL.csv").open(newline="", encoding="utf-8") as f:
        return {r["Designator"] for r in csv.DictReader(f)}


def gerber(path: Path) -> Counter:
    """What a Gerber or drill file draws, each thing with its own aperture, so two files compare whatever their numbering."""
    out, tools, now, region, drill = Counter(), {}, "", None, path.suffix == ".drl"
    macros, text = {}, path.read_text(encoding="utf-8", errors="replace")
    for m in re.finditer(r"%AM(\w+)\*(.*?)%", text, re.S):
        macros[m[1]] = hashlib.sha256(re.sub(r"\s", "", m[2]).encode()).hexdigest()[:12]
    for line in re.sub(r"%AM.*?%", "", text, flags=re.S).splitlines():
        line = line.strip()
        if drill:
            if m := re.match(r"T(\d+)C([\d.]+)", line):
                tools[m[1]] = m[2]
            elif m := re.match(r"T(\d+)$", line):
                now = tools.get(m[1], "")
            elif line.startswith("X") or "G85" in line:
                out[(now, line)] += 1
        elif m := re.match(r"%ADD(\d+)([A-Za-z_]\w*)(?:,([^*]*))?\*%", line):
            tools[m[1]] = (macros.get(m[2], m[2]), m[3])
        elif m := re.match(r"(?:G54)?D(\d\d+)\*", line):
            now, last = tools[m[1]], None
        elif line == "G36*":
            region = []
        elif line == "G37*":
            out[("region", hashlib.sha256("".join(region).encode()).hexdigest())] += 1
            region = None
        elif line.startswith(("X", "Y")) or re.match(r"G0?[123]X", line):
            if region is not None:
                region.append(line)
            elif line.endswith("D02*"):
                last = line
            elif line.endswith("D01*"):
                out[(now, last[:-4] if last else "", line)] += 1
                last = line
            else:
                out[(now, line)] += 1
    return out


def same_as_board() -> list[dict]:
    """The panel's files against the board's: nothing of the board is missing or moved, and only the frame's things are new."""
    res, new = [], {}
    for f in sorted((ROOT / "fab" / "gerbers").iterdir()):
        if f.suffix in (".gbrjob", ".ipc") or "Edge_Cuts" in f.name:
            continue
        g = OUT / "gerbers" / f.name.replace(NAME, f"{NAME}-panel")
        a, b = gerber(f), gerber(g) if g.exists() else Counter()
        new[f.name.replace(NAME, "").lstrip("-.")] = {"board": sum(a.values()), "missing": sum((a - b).values()), "new": sum((b - a).values())}
    holes = len(TOOLING) + BITES * len(TABS)
    want = {"F_Cu.gtl": len(FIDUCIALS), "F_Mask.gts": len(FIDUCIALS) + holes, "B_Mask.gbs": holes, "drl": holes}
    res.append({"check": "copper_mask_paste_print_and_holes_are_the_board's", "ok": len(new) == 9 and all(
        (v["board"] or k == "B_Paste.gbp") and not v["missing"] and v["new"] == want.get(k, 0) for k, v in new.items()), "files": new})
    rows = lambda p: sorted(csv.reader(p.open(encoding="utf-8")))
    a, b = rows(ROOT / "fab" / f"{NAME}-pos.csv"), rows(OUT / f"{NAME}-panel-pos.csv")
    res.append({"check": "every_part_is_where_the_board_has_it", "ok": a == b and len(a) > 1, "parts": len(a) - 1})
    return res


def main() -> int:
    flow = os.environ.get("PCB_FLOW", f"{Path.home()}/modules/pcb-flow/bin/pcb-flow").split()
    checks, shape = build()
    rel = lambda p: str(p.relative_to(ROOT))
    os.chdir(ROOT)
    shutil.rmtree(OUT / "gerbers", ignore_errors=True)
    # --allow-stale: the recorded checks are of the board, and this file is the board with another outline
    r = subprocess.run([*flow, "fab_export.py", "--pcb", rel(PANEL), "--out-dir", rel(OUT), "--out", rel(OUT / "fab_export.json"), "--allow-stale"],
                       capture_output=True, text=True, check=False)
    if r.returncode:
        sys.exit(f"panel: fab_export stopped: {(r.stdout + r.stderr)[-600:]}")
    checks += same_as_board()
    def run(name, *cmd):
        out = OUT / f"{name}.json"
        out.unlink(missing_ok=True)
        r = subprocess.run([*flow, *cmd, "--out", rel(out)], capture_output=True, text=True, check=False)
        if not out.exists():
            sys.exit(f"panel: {name} stopped: {(r.stdout + r.stderr)[-600:]}")
        return json.loads(out.read_text(encoding="utf-8"))["violations"]

    # J4's holes are empty while the board is in its frame, so a bite may sit in the room its header takes later
    found = run("drc", "kc.py", "drc", rel(PANEL))
    j4 = [v for v in found if v["check"] == "npth_inside_courtyard" and len(v["refs"]) == 2 and v["refs"][0] == "J4" and v["refs"][1].startswith("MB")]
    checks.append({"check": "kicad_design_rules", "ok": len(found) == len(j4) and "J4" not in placed(), "bites_in_the_room_of_J4": len(j4),
                   "others": [f'{v["check"]} {v["refs"]}' for v in found if v not in j4]})
    # the board's own warnings are in reports/gate-dfm.json; the panel may add none
    # it gets what the board's own check gets: the parts list, the schematic and the picture check of the parts' turns
    found = run("dfm", "dfm_check.py", "--pcb", rel(PANEL), "--fab-dir", rel(OUT), "--parts", "parts/parts.json",
                "--schematic", rel(SRC.with_suffix(".kicad_sch")), "--visual", "fab/cpl_visual.json")
    ours, board = (json.loads(f.read_text(encoding="utf-8")) for f in (OUT / "dfm.json", ROOT / "reports" / "gate-dfm.json"))
    own = [v["msg"] for v in board["warnings"]]
    left_out = sorted(set(board["coverage"]["ran"]) - set(ours["coverage"]["ran"]))
    checks.append({"check": "factory_limits", "ok": sorted(v["msg"] for v in found) == sorted(own) and not left_out,
                   "the_board_s_own_warnings": len(own), "others": [v["msg"] for v in found if v["msg"] not in own],
                   "tests": len(ours["coverage"]["ran"]), "tests_only_the_board_had": left_out})
    report = {"board": SRC.name, "board_sha256": hashlib.sha256(SRC.read_bytes()).hexdigest(), **shape, "checks": checks,
              "status": "pass" if all(c["ok"] for c in checks) else "fail"}
    (OUT / "panel.json").write_text(json.dumps(report, indent=1) + "\n", encoding="utf-8")
    for c in checks:
        print("ok  " if c["ok"] else "FAIL", {k: v for k, v in c.items() if k != "ok"})
    print("panel:", report["status"])
    return report["status"] != "pass"


if __name__ == "__main__":
    raise SystemExit(main())
