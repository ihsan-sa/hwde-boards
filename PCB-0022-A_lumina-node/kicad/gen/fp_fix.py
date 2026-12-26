#!/usr/bin/env python3
"""fp_fix.py - bring pulled EasyEDA footprints onto the datasheet land patterns.

fp_verify (P3) found these pulled footprints off their datasheet drawings.
Each fix moves/resizes pads to the extraction in parts/<lcsc>.json (kept in the
pulled footprint's own frame, which fp_verify aligns), sets THT drills to the
drawing, and regrows the courtyard to pads + 0.25 mm. Idempotent. A lib_pull
--overwrite undoes this: re-run this script after any re-pull.
"""
import re
from pathlib import Path

LIB = Path(__file__).resolve().parents[2] / "lib" / "aiee.pretty"


def smd(num, x, y, w, h, shape="rect"):
    return (f'\t(pad {num} smd {shape} (at {x:.4f} {y:.4f} 0) (size {w:.4f} {h:.4f}) '
            f'(layers F.Cu F.Paste F.Mask))')


def soic_row(n_per_side, pitch, row, w, h, shape="roundrect"):
    """pins 1..n on +y row left->right, n+1..2n on -y row right->left."""
    pads = []
    x0 = -(n_per_side - 1) * pitch / 2
    for i in range(n_per_side):
        pads.append(smd(i + 1, x0 + i * pitch, row / 2, w, h, "rect"))
    for i in range(n_per_side):
        pads.append(smd(2 * n_per_side - i, x0 + i * pitch, -row / 2, w, h, "rect"))
    return pads


def rewrite(name, new_pads=None, drill=None, body=None):
    f = LIB / f"{name}.kicad_mod"
    s = f.read_text()
    lines = s.split("\n")
    if new_pads is not None:
        keep = [l for l in lines if not l.lstrip().startswith("(pad ")]
        # insert new pads before the first fp_circle/model/courtyard line
        idx = next(i for i, l in enumerate(keep) if "(model" in l or "F.CrtYd" in l)
        keep[idx:idx] = new_pads
        lines = keep
    s = "\n".join(lines)
    if drill is not None:
        s = re.sub(r"\(drill [0-9.]+\)", f"(drill {drill})", s)
    # courtyard: union of the old one and pads + 0.25
    xs, ys = [], []
    for m in re.finditer(r"\(pad \S+ \S+ \S+ \(at ([-0-9.]+) ([-0-9.]+)[^)]*\) \(size ([0-9.]+) ([0-9.]+)\)", s):
        x, y, w, h = map(float, m.groups())
        xs += [x - w / 2 - 0.25, x + w / 2 + 0.25]
        ys += [y - h / 2 - 0.25, y + h / 2 + 0.25]
    for m in re.finditer(r"\(fp_line \(start ([-0-9.]+) ([-0-9.]+)\) \(end ([-0-9.]+) ([-0-9.]+)\) \(layer F.CrtYd\)", s):
        a, b, c, d = map(float, m.groups())
        xs += [a, c]
        ys += [b, d]
    if body:  # [w, h] body (+0.25) the courtyard must also cover
        xs += [-body[0] / 2 - 0.25, body[0] / 2 + 0.25]
        ys += [-body[1] / 2 - 0.25, body[1] / 2 + 0.25]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    s = "\n".join(l for l in s.split("\n") if "F.CrtYd" not in l)
    cy = [f"\t(fp_line (start {a:.3f} {b:.3f}) (end {c:.3f} {d:.3f}) (layer F.CrtYd) (width 0.05))"
          for a, b, c, d in ((x0, y0, x1, y0), (x1, y0, x1, y1), (x1, y1, x0, y1), (x0, y1, x0, y0))]
    lines = s.split("\n")
    idx = next(i for i, l in enumerate(lines) if "(model" in l)
    lines[idx:idx] = cy
    f.write_text("\n".join(lines))
    print("fixed", name, f"courtyard {x1 - x0:.2f} x {y1 - y0:.2f}")


def main():
    # U2 LM74700 DBV0006A: TI land 1.1 x 0.6 pads, 2.6 mm row centres
    p = []
    for i, x in enumerate((-0.95, 0.0, 0.95)):
        p.append(smd(i + 1, x, 1.3, 0.6, 1.1))
        p.append(smd(6 - i, x, -1.3, 0.6, 1.1))
    rewrite("SOT-23-6_L2.9-W1.6-P0.95-LS2.8-BL_TI-DBV", p)

    # U3 TPS54360 DDA: 0.5 x 2.2 pads, 5.75 row centres, thermal land
    # 3.1 x 2.4 (mask opening) with 6 x 0.3 mm vias to GND
    p = soic_row(4, 1.27, 5.75, 0.5, 2.2)
    # thermal land copper + mask only; its paste is window-pane apertures
    # laid between the vias (0.35 mm from each via centre, so no paste over
    # a barrel) at ~53 % of the land (IPC-7093 / TI SLUA271: 50-70 %)
    p.append(smd(9, 0, 0, 3.1, 2.4).replace("F.Cu F.Paste F.Mask", "F.Cu F.Mask"))
    for x in (-1.0, 0.0, 1.0):
        for y in (-0.6, 0.6):
            p.append(f"\t(pad 9 thru_hole circle (at {x:.3f} {y:.3f}) (size 0.82 0.82) (drill 0.3) "
                     "(layers *.Cu *.Mask) (zone_connect 2))")
    panes = [(-1.5, -1.15, 1.5, -0.95), (-1.5, -0.25, 1.5, 0.25), (-1.5, 0.95, 1.5, 1.15)]
    for y0, y1 in ((-0.95, -0.25), (0.25, 0.95)):
        for x0, x1 in ((-1.5, -1.35), (-0.65, -0.35), (0.35, 0.65), (1.35, 1.5)):
            panes.append((x0, y0, x1, y1))
    for x0, y0, x1, y1 in panes:
        p.append(f'\t(pad "" smd rect (at {(x0 + x1) / 2:.4f} {(y0 + y1) / 2:.4f} 0) '
                 f'(size {x1 - x0:.4f} {y1 - y0:.4f}) (layers F.Paste))')
    rewrite("SOIC-8_L5.0-W4.0-P1.27-LS6.0-BL-EP2.0", p)

    # U7 UCC27524 D0008A: 1.55 x 0.6 pads, 5.4 row centres
    rewrite("SOIC-8_L4.9-W3.9-P1.27-LS6.0-BL", soic_row(4, 1.27, 5.4, 0.6, 1.55))
    # U8 SN74AHCT125 D (R-PDSO-G14): same land
    rewrite("SOIC-14_L8.7-W3.9-P1.27-LS6.0-BL", soic_row(7, 1.27, 5.4, 0.6, 1.55))

    # THT drills per the vendor drawings / lead fit
    rewrite("CONN-TH_2P-P7.62_DB910-7.62-2P", drill=1.6)      # drawing 1.60
    rewrite("CONN-TH_P5.08_KF128-5.08-2P", drill=1.4)          # drawing 1.40
    # XF-507P: the drawing's 2.70 leaves 0.08 mm over the 2.0 x 1.7 L-leg's
    # diagonal (2.62), under JLC's -0.08 plating tolerance; 2.8 mm stays
    # within 0.1 of the drawing and gives 0.18 mm (IPC-2222 level C)
    # courtyard also covers the ATO blade fuse body that sits in it (19.1 x 5.1)
    rewrite("CONN-TH_XF-507P", drill=2.8, body=(19.5, 5.1))

    # TP1-TP5 C172771: the pulled pin-1 silk dot sits on the ring pad and
    # gets clipped by the mask (board_init silk_over_copper); drop it
    # courtyard regrown over the 2.0 x 1.25 custom pad's copper (its 0.1 mm
    # outline makes 2.1 x 1.35; the anchor pad alone is 0.005 mm)
    rewrite("SMD-1_L2.0-W1.25-C172771", body=(2.1, 1.35))
    f = LIB / "SMD-1_L2.0-W1.25-C172771.kicad_mod"
    f.write_text("\n".join(l for l in f.read_text().split("\n")
                           if not ("fp_circle" in l and "F.SilkS" in l)))

    # Q4-Q7 BSC028N06LS3G PG-TDSON-8 EP (pad 9, 4.5 x 4.0 at y -0.71):
    # paste off the land, 3 x 3 window panes 1.2 x 1.05 (11.34 mm2, 63 %;
    # IPC-7093 50-70 %), as Q1's EP. No vias under these lands on the board;
    # a via added later must stay 0.35 mm from every pane.
    name = "PG-TDSON-8_L5.9-W5.2-P1.27-LS6.2-BL-EP"
    f = LIB / f"{name}.kicad_mod"
    lines = [l for l in f.read_text().split("\n")
             if not l.lstrip().startswith('(pad ""')]
    lines = [l.replace("F.Cu F.Paste F.Mask", "F.Cu F.Mask")
             if l.lstrip().startswith("(pad 9 ") else l for l in lines]
    idx = max(i for i, l in enumerate(lines) if l.lstrip().startswith("(pad ")) + 1
    lines[idx:idx] = [f'\t(pad "" smd rect (at {x:.4f} {-0.71 + y:.4f} 0) '
                      f'(size 1.2000 1.0500) (layers F.Paste))'
                      for y in (-1.33, 0.0, 1.33) for x in (-1.5, 0.0, 1.5)]
    f.write_text("\n".join(lines))
    rewrite(name)

    # U1 ESP32-WROOM-32E: the pulled .wrl's origin is 3.78 mm off its body
    # centre, so with the footprint's rotate 180 and a zero offset the body
    # sat at x -8.97..16.53 (6.2 mm past the courtyard, antenna over the
    # pins). Offset x -7.557 puts it at -16.53..8.97 inside the courtyard
    # (-16.55..10.30), antenna over the pad-free -x end. Rotate stays 180
    # (rotate 0 fits the box but mirrors the antenna onto the pins).
    f = LIB / "WIFI-SMD_ESP32-WROOM-32E.kicad_mod"
    s = re.sub(r"\(rotate \(xyz 0 0 0\)\)", "(rotate (xyz 0 0 180))", f.read_text())
    s = re.sub(r"(\.wrl\"\s*\(offset \(xyz )[-0-9.]+ ", r"\g<1>-7.557 ", s)
    f.write_text(s)


if __name__ == "__main__":
    main()
