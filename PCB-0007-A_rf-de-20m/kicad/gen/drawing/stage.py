"""Switching stage page of the 20 MHz amplifier, drawn by schem_draw.py."""


def draw(p):
    p.title("Switching stage", "A 20 MHz drive signal switches two GaN transistors that pull SW to ground.")

    s = p.section("drive", "1  Drive input", "20 MHz square wave, 0 to 5 V. 100R || 100R = 50 ohm, to match the source.")
    j = s.ic("J201", (0, 0), right="5", bottom="1 2 3 4", w=6)
    r = s.bank(j["5"].right(5), ["R201", "R202"])
    s.wire(j["5"], r[0].start)
    s.label(s.wire(r[1].start, r[1].start.right(5)), "right")

    s = p.section("dsup", "2  Driver supply", "The bead keeps the driver's fast current pulses off the 5 V supply.")
    f = s.put("FB201", (0, 0), "right", pin="+5V")
    s.power(s.wire(f.start, f.start.left(6)))
    c = s.bank(f.end.right(4), ["C213", "C201", "C202"])
    s.wire(f.end, c[0].start)
    s.power(c[2].start)

    s = p.section("sw", "3  Gate driver and switches", "U201 turns both transistors on and off together.")
    u = s.ic("U201", (0, 0), left="IN+ - IN-", right="OUTH - OUTL", top="VDD - - -", bottom="GND", w=8)
    on, off = u["OUTH"].right(7), u["OUTL"].right(9)
    s.wire(u["OUTL"], off)
    s.wire(u["OUTH"], on)
    s.name(u["OUTH"].right(0.5))
    y = {"R203": -5, "R205": -2, "R206": 3, "R204": 6}
    q = {}
    for ref, dy in y.items():
        a = on if ref in ("R203", "R204") else off
        q[ref] = s.put(ref, a.right(4 if a is off else 6).to_y(u["OUTH"].y + dy), "right")
        s.wire(a, a.to_y(q[ref].start.y), q[ref].start)
    for fet, r1, r2 in (("Q201", "R203", "R205"), ("Q202", "R206", "R204")):
        g = q[r1].end.right(4)
        s.wire(q[r1].end, g, g.to_y(q[r2].end.y), q[r2].end)
        t = s.put(fet, g.right(7).down(1.5), "down", kind="nmos")
        s.wire(g.down(1.5), t["GATE"])
        s.name(g.down(1.5).right(0.5))
        s.label(t["DRAIN"], "right")

    s = p.section("choke", "4  Supply choke", "Feeds steady current from the supply. The switch turns it into pulses.")
    c = s.bank((0, 0), ["C207", "C208", "C209"])
    d = s.bank((0, 6.5), ["C210", "C211", "C212"])
    s.power(c[0].start)
    s.wire(c[0].start, c[0].start.left(1), d[0].start.left(1), d[0].start)
    l = s.chain(c[-1].start.right(5), ["L201", "L202"], "right", gap=10)
    s.wire(c[-1].start, l[0].start)
    s.label(s.wire(l[1].end, l[1].end.right(3)), "right")

    s = p.section("shunt", "5  Capacitance across the switch", "Lowers the peak on SW. Only C204 is fitted, the rest are pads for tuning.")
    c = s.bank((0, 0), ["C204", "C203"])
    d = s.bank((0, 6.5), ["C205", "C206"])
    s.wire(c[0].start, c[0].start.left(1), d[0].start.left(1), d[0].start)
    s.label(c[0].start.left(1), "left")

    s = p.section("why", "6  Why these values")
    s.note("Each gate has its own 4R7 to turn on and 4R7 to turn off, so neither\n"
           "transistor's gate rings against the other. U201 sees two in parallel:\n"
           "4.7 / 2 = 2.35 ohm (2 or more needed), so at most 5 / 2.35 = 2.13 A.", "Gate resistors")
    s.note("2 x 470 nH = 0.94 uH, 118 ohm at 20 MHz. Two, because no\n"
           "single coil had enough of both inductance and current rating.", "Choke L201 and L202")
    p.rows([("drive", "dsup"), "sw"], ["choke", "shunt"], ["why"])
