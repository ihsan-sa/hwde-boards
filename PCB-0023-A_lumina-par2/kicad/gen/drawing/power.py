"""Supplies page of the LUMINA par driver, drawn by schem_draw.py."""


def draw(p):
    p.title("Supplies", "24 V goes straight through to the next light. This board takes its share through a fuse and makes 5 V from it.")

    s = p.section("io", "1  24 V in and out", "V+, ground and the data wire. J2 feeds the next light.")
    for ref, x, d in (("J1", 0, "data in"), ("J2", 21, "data out")):
        j = s.ic(ref, (x, 0), right="1 2 3", w=9, says={"1": "24 V", "2": d, "3": "ground"})
        s.power(s.wire(j["1"], j["1"].right(3)), side="right")
        s.label(s.wire(j["2"], j["2"].right(3)), "right")
        g = s.wire(j["3"], j["3"].right(2.5))
        s.power(s.wire(g, g.down(1)))
        if ref == "J1":
            s.put("TP9", s.wire(g, g.right(6), g.right(6).down(1)), "down")
    s.note("Up to 8 A may pass through to the other lights. The fuse for that is at the 24 V supply.")

    s = p.section("prot", "2  Protection", "Guards this board against a short, a swapped supply and voltage spikes.")
    f = s.put("F1", (0, 0), "right", text="below")
    s.power(s.wire(f.start, f.start.left(2)))
    d = s.put("D1", s.wire(f.end, f.end.right(8)), "right", pin="2", text="above")
    s.name(f.end.right(2))
    v = s.wire(d.end, d.end.right(5))
    s.put("D2", v, "down", kind="zener", anode="2")
    x = v
    for r, dx in (("C1", 8), ("C2", 8), ("C3", 9)):
        x = s.wire(x, x.right(dx))
        s.put(r, x, "down")
    s.power(v)
    q = s.put("TP1", v.right(3), "up")
    s.note("F1 blows if this board shorts. D1 blocks a supply connected the wrong way round.\n"
           "D2 starts to conduct above 30 V and holds a spike to about 48 V (datasheet).")

    s = p.section("buck", "3  5 V supply", "Feeds the logic. It starts once the input is above about 15 V.")
    u = s.ic("U1", (0, 0), left="5 - - - 4", right="1 - - 6 - - 3", bottom="2", w=9)
    a = u["5"].left(5)
    s.wire(u["5"], a)
    r3 = s.put("R3", s.wire(a, a.down(1)), "down", text="left")
    s.wire(r3.end, u["4"])
    s.put("R4", r3.end, "down", text="left")
    b = s.wire(a, a.left(10))
    s.put("C5", b, "down", text="left")
    c = s.wire(b, b.left(9))
    s.put("C4", c, "down", text="left")
    s.power(a)
    k = u["1"].right(4)
    s.wire(u["1"], k)
    c6 = s.put("C6", k, "down")
    s.wire(u["6"], c6.end)
    m = s.wire(c6.end, c6.end.right(8))
    s.put("D3", m, "down")
    l = s.put("L1", s.wire(m, m.right(4)), "right", text="above")
    o = s.wire(l.end, l.end.right(4))
    r1 = s.put("R1", o, "down")
    y = u["3"]
    n = s.wire(r1.end, r1.end.down(3))
    s.put("R2", n, "down")
    s.wire(y, y.right(2), y.right(2).to_y(n), n)
    s.name(n.left(4))
    c7 = s.wire(o, o.right(9))
    s.put("C7", c7, "down")
    c8 = s.wire(c7, c7.right(7))
    s.put("C8", c8, "down")
    s.power(c7)
    q = s.put("TP2", c7.right(3), "up")
    r5 = s.chain(s.wire(c8, c8.right(8)), ["R5", "D4"], gap=2)
    s.table([("What", "Sum", "Where the numbers come from"),
             ("Output", "0.765 V x (1 + 120k / 22k) = 4.94 V", "0.765 V: datasheet"),
             ("Starts at", "1.25 V x (100k + 9.1k) / 9.1k = 15.0 V", "1.25 V: datasheet"),
             ("Ripple in L1", "(24 - 4.94) x 4.94 / (24 x 47 uH x 700 kHz) = 0.12 A", "700 kHz: datasheet"),
             ("Power light D4", "(4.94 V - 2.0 V) / 1k = 2.9 mA", "2.0 V: assumed for a red LED")])

    p.rows(["io", "prot"], ["buck"])
