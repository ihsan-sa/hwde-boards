"""Supplies page of the LUMINA flash driver, drawn by schem_draw.py."""



def last(n, supply=24.0, watts=42.0, lead=5 * 2 * 0.0209, link=2 * 2 * 0.0209):
    """Voltage at the last of n lights that each take the same power."""
    v = [supply] * n
    for _ in range(200):
        i = [watts / x for x in v]
        at = supply - lead * sum(i)
        for k in range(n):
            at -= link * sum(i[k:]) if k else 0
            v[k] = at
    return v[-1]


def draw(p):
    p.title("Supplies", "24 V goes straight through to the next light. This board takes its share through a fuse and makes 12 V and 5 V from it.")

    s = p.section("io", "1  24 V in and out", "V+, ground and the data wire. J2 feeds the next light.")
    for ref, x, d in (("J1", 0, "data in"), ("J2", 21, "data out")):
        j = s.ic(ref, (x, 0), right="3 2 1", w=9, says={"3": "24 V", "2": d, "1": "ground"})
        s.power(s.wire(j["3"], j["3"].right(3)), side="right")
        s.label(s.wire(j["2"], j["2"].right(3)), "right")
        g = s.wire(j["1"], j["1"].right(2.5))
        s.power(s.wire(g, g.down(1)))
        if ref == "J1":
            s.put("TP4", s.wire(g, g.right(6), g.right(6).down(1)), "down")
    s.note("Up to 8 A may pass through to the other lights. The fuse for that is at the 24 V supply.")

    s = p.section("prot", "2  Protection", "Guards this board against a short, a swapped supply and voltage spikes.")
    f = s.put("F1", (0, 0), "right", text="below")
    s.power(s.wire(f.start, f.start.left(2)))
    a = s.wire(f.end, f.end.right(5))
    b = s.wire(a, a.right(11))
    s.put("TP5", a, "up")
    r = s.chain(b, ["R1", "R2"], gap=2)
    s.label(s.wire(r[0].end, r[0].end.right(2)), "right")
    d = s.put("D1", s.wire(b, b.right(9)), "right", pin="2", text="above")
    s.name(a.right(6.5))
    v = s.wire(d.end, d.end.right(9))
    s.put("D2", v, "down", kind="zener", anode="2")
    x = v
    for c, dx in (("C1", 8), ("C2", 8), ("C3", 9)):
        x = s.wire(x, x.right(dx))
        s.put(c, x, "down")
    s.power(v)
    s.put("TP1", v.right(4), "up")
    s.note("F1 blows if this board shorts. D1 blocks a supply connected the wrong way round, and keeps the flash capacitors from feeding the other lights.\n"
           "D2 starts to conduct above 30 V and holds a spike to about 48 V (datasheet).\n"
           "BLEED_HOLD tells the charger page that 24 V is there: 24 V x 22k / (100k + 22k) = 4.3 V. When it goes away, the flash capacitors are emptied.")

    s = p.section("buck", "3  12 V supply", "Feeds the op-amp and the comparators, which switch the flash.")
    u = s.ic("U1", (0, 0), left="5 - 4", right="1 - - 6 - - 3", bottom="2", w=9)
    a = u["5"].left(3)
    s.wire(u["5"], a)
    s.wire(u["4"], a.to_y(u["4"]), a)
    b = s.wire(a, a.left(4))
    s.put("C5", b, "down", text="left")
    c = s.wire(b, b.left(9))
    s.put("C4", c, "down", text="left")
    s.power(b)
    k = u["1"].right(4)
    s.wire(u["1"], k)
    c6 = s.put("C6", k, "down")
    s.wire(u["6"], c6.end)
    m = s.wire(c6.end, c6.end.right(8))
    s.put("D3", m, "down")
    l = s.put("L1", s.wire(m, m.right(4)), "right", text="above")
    o = s.wire(l.end, l.end.right(4))
    r3 = s.put("R3", o, "down")
    n = s.wire(r3.end, r3.end.down(3))
    s.put("R4", n, "down")
    y = u["3"]
    s.wire(y, y.right(2), y.right(2).to_y(n), n)
    s.name(n.left(4))
    c7 = s.wire(o, o.right(10))
    s.put("C7", c7, "down")
    c8 = s.wire(c7, c7.right(11))
    s.put("C8", c8, "down")
    s.power(c7)
    s.put("TP2", c7.right(4), "up")
    s.table([("What", "Sum", "Where the numbers come from"),
             ("Output", "0.765 V x (1 + 147k / 10k) = 12.0 V", "0.765 V: datasheet"),
             ("Ripple in L1", "(24 - 12) x 12 / (24 x 47 uH x 700 kHz) = 0.18 A", "700 kHz: datasheet")])

    s = p.section("five", "4  5 V supply", "Feeds the logic and the small computer U5.")
    u = s.ic("U2", (0, 0), left="3", right="1", bottom="2", w=9)
    a = u["3"].left(5)
    s.wire(u["3"], a)
    s.put("C9", a, "down", text="left")
    s.power(a)
    o = u["1"].right(4)
    s.wire(u["1"], o)
    s.put("C10", o, "down")
    s.power(o)
    q = s.wire(o, o.right(9))
    s.put("TP3", q.left(4), "up")
    s.chain(q, ["R5", "D4"], gap=2)
    s.note("D4 is lit while 5 V is on: (5 V - 2 V) / 1k = 3 mA. The 2 V is assumed for a red LED.")

    n = [1, 2, 3, 4, 5]
    s = p.section("chain", "5  How many lights on one supply", "Voltage at the last light while every light charges.")
    s.plot([(n, [last(k) for k in n], "24 V supply")], x="Lights in the chain", y="V at the last light", size=(40, 14), ylim=(18, 24),
           points=[(4, last(4), f"4 lights: {last(4):.1f} V")])
    s.note(f"Four lights take {4 * 42 / 22:.1f} A or so. A fifth goes over the 8 A that may pass through a board.\n"
           "Worked out for 42 W a light, a 5 m lead and 2 m between lights, in 1 mm2 wire (AWG 18, 20.9 mohm a metre), there and back.")
    a = p.about("Where the power goes")
    a.flow([("24 V", "J1"), ("Fuse F1, diode D1", "VIN"), ("Supply U1", "12 V"), ("Supply U2", "5 V")])
    a.table([("Name", "Feeds"), ("V+", "J2, and this board's fuse"), ("VIN", "the 12 V supply and the charger"),
             ("+12V", "op-amp U20, comparators U23 and U24, and U2"), ("+5V", "U3, U4, U5, the timers U21 and U22, and the heat sensors"),
             ("BANK", "made by the charger, about 23 V: the flash LED")], side="right")
    p.rows(["io", "prot"], ["buck", "five"], ["chain"])
