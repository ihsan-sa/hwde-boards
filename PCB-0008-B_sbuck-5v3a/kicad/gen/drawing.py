"""How the 5 V 3 A buck schematic is drawn: schem_draw.py runs draw(p). The nets come from the sheet itself."""


def draw(p):
    p.title("5 V, 3 A buck converter",
            "PCB-0008-B.  Turns 7 to 18 V into a steady 5 V at up to 3 A.")

    s = p.section("input", "1  Power in", "A fuse, then a transistor that blocks a supply wired backwards.")
    j = s.ic("J1", (0, 0), right="2 - 1", w=4)
    f = s.put("F1", s.wire(j["2"], j["2"].right(5)), "right")
    s.name(j["2"].right(0.5))
    q = s.put("Q1", s.wire(f.end, f.end.right(6)), "left", kind="pmos", text="above", pin="5")
    s.name(f.end.right(2.5))
    o = s.wire(q["1"], q["1"].right(4))
    d = s.put("D2", o, "down", pin="K")
    s.label(s.wire(o, o.right(2)), "right")
    g = q["4"]
    s.wire(g, g.to_y(d.end), d.end)
    s.put("R1", s.wire(g.to_y(d.end), g.to_y(d.end).down(1)), "down")
    s.name(g.to_y(d.end).right(0.5))
    s.note("Wired right: R1 pulls the gate low and Q1 is on.\nWired backwards: the gate is not below the source,\n"
           "so Q1 stays off.\nD2 keeps the gate within 15 V of the source.\nQ1 is rated for 25 V there.", "Q1", side="right")
    s.note("At most 2.44 A flows in here, so a 5 A fuse\nstays whole. It blows if U1 fails as a short.", "F1", side="right")

    s = p.section("incaps", "2  Input capacitors", "U1 draws its current in pulses. These supply the pulses.")
    b = s.put("C4", (0, 0), "down", kind="cp")
    c = s.bank(s.wire(b.start, b.start.right(10)), ["C5", "C6", "C7", "C8", "C9"])
    s.wire(b.end, c[0].end)
    s.label(b.start, "left")
    s.put("TP1", s.wire(c[-1].start, c[-1].start.right(6)), "up")
    s.note("Worst case: half the load, 3 A / 2 = 1.5 A rms, at 10 V in.\n"
           "C4's 80 mOhm is there on purpose. It calms the ringing when a live supply is plugged in.")

    s = p.section("chip", "3  Converter", "U1 switches +VIN on and off 500 000 times a second.")
    u = s.ic("U1", (0, 0), left="VIN - EN - RT/CLK - COMP", right="BST - - SW - - FB", bottom="GND EP", w=10)
    s.label(s.wire(u["VIN"], u["VIN"].left(2)), "left")
    c = u["COMP"]
    r = s.chain(s.wire(c, c.left(3)), ["R5", "C2"], gap=2)
    s.name(r[0].end.down(1.5))
    s.name(c.left(2.5))
    s.put("R4", s.wire(u["RT/CLK"], (c.x - 11.5, u["RT/CLK"].y), (c.x - 11.5, c.y)), "down")
    s.name(u["RT/CLK"].left(2.5))
    e = s.wire(u["EN"], (c.x - 19.5, u["EN"].y))
    s.name(u["EN"].left(2.5))
    s.put("R3", s.wire(e, e.to_y(c)), "down")
    r = s.put("R2", e, "up")
    s.label(r.end, "left")
    s.put("TP5", s.wire(e, e.left(3)), "down", text="left")
    b = s.put("C1", s.wire(u["BST"], u["BST"].right(3)), "down")
    s.wire(b.end, u["SW"])
    s.label(s.wire(b.end, b.end.right(8)), "right")
    s.note("100 000 / R4 in k = 100 000 / 200 = 500 kHz", "Switching speed", side="right")
    s.note("It turns on at 6.23 V and off at 5.33 V.\nOff: 1.09 + 1.1 x R2/R3 - 5.5 uA x R2\n"
           "= 1.09 + 4.81 - 0.58 = 5.33 V", "When it starts: R2 and R3", side="right")
    s.note("R5 and C2 here, C3 in box 4 and C14 in box 5 keep\nthe 5 V steady when the load changes. When it jumps\n"
           "from 0 to 3 A at 12 V in, the 5 V dips 0.09 to 0.17 V\nand is back within 2 % in about 0.1 ms. Simulated,\nnot measured on a board.", "Loop", side="right")
    s.note("C1 lifts the supply of the upper switch\nin U1 above +VIN, so it can turn on fully.", "C1", side="right")

    s = p.section("filter", "5  Output filter", "The coil and capacitors turn the pulses on SW into a smooth 5 V.")
    l = s.put("L1", (4, 0), "right", pin="1")
    n = s.wire(l.start, l.start.left(4))
    s.label(n, "left")
    r = s.chain(n, ["R9", "C16"], gap=2, text="left")
    s.name(r[0].end.down(1.5))
    s.put("TP2", n.right(2), "up")
    c = s.bank(s.wire(l.end, l.end.right(3)), ["C10", "C11", "C12", "C13", "C15"])
    b = s.put("C14", s.wire(c[-1].start, c[-1].start.right(8)), "down", kind="cp")
    s.wire(c[-1].end, b.end)
    s.power(c[0].start)
    s.text((9, 6), "R9 and C16 are not fitted. They are spare places\nto calm ringing on SW, if a test shows any.")
    vs = [7 + 0.5 * i for i in range(23)]
    pk = [3 + (v - 5) * 5 / (v * 6.8 * 0.5) / 2 for v in vs]
    s.plot([(vs, pk, "")], x="Input, V", y="Peak, A", title="Peak current in L1 at 3 A out",
           points=[(18, 3 + 0.531, "3.53 A at 18 V")], size=(16, 6), side="right", ylim=(3.0, 3.8))
    s.note("Ripple = (Vin - 5) x 5 / (Vin x 6.8 uH x 500 kHz)\n= 0.86 A at 12 V, 1.06 A at 18 V\n"
           "Ripple left on the 5 V: about 5 mV\n\n"
           "C14 holds the 5 V up when the load jumps.", side="right")

    s = p.section("feedback", "4  Sets 5.0 V", "U1 adjusts itself until FB is 0.8 V.")
    r = s.chain((0, 0), ["R6", "R7"], gap=2)
    m = r[0].end.down(1)
    s.power(r[0].start)
    c = s.put("C3", s.wire(r[0].start, r[0].start.right(8)), "down")
    s.wire(m, m.right(8), c.end)
    s.label(s.wire(m.right(8), m.right(12)), "right")
    s.put("TP4", s.wire(m, m.left(3)), "down", text="left")
    s.note("0.8 V x (1 + R6 / R7)\n= 0.8 x (1 + 105 / 20) = 5.00 V\nBoth are 0.1 % parts.\n\n"
           "C3 lets FB see quick changes\nin the 5 V sooner.", side="right")

    s = p.section("output", "6  5 V out", "The light shows that the 5 V is there.")
    j = s.ic("J2", (12, 0), left="2 - 1", w=4)
    r = s.chain(s.wire(j["2"], j["2"].left(10)), ["R8", "D1"], gap=2, text="left")
    s.power(r[0].start)
    s.name(r[0].end.down(1.5))
    s.put("TP3", j["2"].left(5), "up")
    s.note("(5 - 2.8) V / 2.2 k = 1 mA in D1\n\nJ1 and J2 look the same.\nThe supply goes in J1 only.", side="right")

    s = p.section("mech", "7  Ground points and holes", "TP7 sits next to the +5 V pad, for a scope's ground clip.")
    s.put("TP6", (0, 0), "up")
    s.put("TP7", (5, 0), "up")
    for i in range(4):
        s.mark(f"H{i + 1}", (12 + 6 * i, -1))

    a = p.about("How it works")
    a.flow([("7 to 18 V in", "J1"), ("Fuse and Q1", "protection"), ("U1 switches", "500 kHz"),
            ("L1 and capacitors", "smooth it"), ("5 V, 3 A out", "J2")])

    p.rows(["input", "incaps"], ["chip", "feedback"], ["filter", ("output", "mech")])
