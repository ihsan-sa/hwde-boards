"""Supplies page of the LUMINA colour light board, drawn by schem_draw.py."""


def draw(p):
    p.title("Supplies", "12 V, 3.3 V and 48 V arrive from the carrier. This version uses only the 12 V and the 3.3 V.")

    s = p.section("conn", "1  Power connector", "Plugs onto J3 of the carrier.")
    j = s.ic("J3", (0, 0), left="1 3 5 7 8 9 14", right="2 4 6 - 10 12 - 11 13", w=17,
             says={**{n: "ground" for n in "1 3 5 7 8 9 14".split()}, **{n: "48 V in" for n in "246"},
                   "10": "12 V in", "12": "12 V in", "11": "3.3 V in", "13": "3.3 V in"})
    a = j["1"].left(2)
    s.wire(j["1"], a, a.to_y(j["14"]), j["14"])
    for n in "3 5 7 8 9".split():
        s.wire(j[n], a.to_y(j[n]))
    s.power(s.wire(a.to_y(j["14"]), a.to_y(j["14"]).down(1.5)))
    for pins in ("2 4 6", "10 12", "11 13"):
        q = [j[n] for n in pins.split()]
        b = q[0].right(2)
        s.wire(q[0], b, b.to_y(q[-1]), q[-1])
        for m in q[1:-1]:
            s.wire(m, b.to_y(m))
        s.power(s.wire(b, b.right(2.5)), side="right")
    s.note("The rows look swapped against the carrier's page. The socket is on\nthe underside of this board, so left and right change places.")

    s = p.section("caps", "2  Supply capacitors", "Close to the connector. Each chip has its own small one too.")
    a = s.put("C101", (0, 0), "down")
    b = s.put("C102", (11, 0), "down")
    s.wire(a.start, b.start)
    s.wire(a.end, b.end)
    s.power(a.start)
    s.power(a.end)
    a = s.put("C103", (28, 0), "down", pin="2")
    b = s.put("C104", (39, 0), "down", pin="2")
    c = s.put("C105", (50, 0), "down", pin="1")
    s.wire(a.start, b.start, c.start)
    s.wire(a.end, b.end, c.end)
    s.power(a.start)
    s.power(a.end)

    s.table([("Supply", "Carrier can give", "This board takes"),
             ("+12V", "0.75 A", "about 0.64 A"), ("+3V3", "0.25 A", "logic only"), ("+48V_SW", "0.25 A", "nothing")])
    s.note("The LEDs take (4.8 V + 3 x 6.8 V) x 0.274 A = 6.9 W. The drivers waste about a tenth, so 6.9 W / 0.9 / 12 V = 0.64 A.")

    s = p.section("tp", "4  Test points and hole", "For a meter probe, and an M3 screw.")
    for x, r in ((0, "TP101"), (9, "TP102"), (18, "TP103")):
        q = s.put(r, (x, 0), "up")
        s.label(s.wire(q.start, q.start.down(1)), "right")
    s.mark("H5", (30, 0))

    s = p.section("sw", "3  48 V switch, not fitted", "Space for a later version that needs 48 V. None of these parts are on the board, so the 48 V stops at the connector.")
    q = s.put("Q101", (0, 0), "right", pin="S", flip=True, text="above")
    i = q["S"].left(8)
    s.wire(q["S"], i)
    s.power(i)
    b = s.put("R104", s.wire(i, i.left(9)), "down")
    o = q["D"].right(4)
    s.wire(q["D"], o)
    g = q["G"].down(2)
    s.wire(q["G"], g)
    r1 = s.put("R101", i, "down")
    s.wire(r1.end, r1.end.to_y(g), g)
    c8 = s.put("C108", o, "down", pin="2")
    s.wire(c8.end, c8.end.to_y(g), g)
    c = s.bank(s.wire(o, o.right(11)), ["C106", "C107"])
    s.name(o.right(1))
    r2 = s.put("R102", g, "down")
    n = s.put("Q102", s.wire(r2.end, r2.end.down(2)), "down", pin="D")
    r3 = s.put("R103", s.wire(n["G"], n["G"].left(5)), "left", text="above")
    s.label(r3.end, "left")
    s.text(n["S"].right(15).up(0.5), "EN_OK high turns Q102 on, and Q102 pulls the\ngate of Q101 down through R102. C108 slows the\nrise, so C106 and C107 fill gently.\nR104 drains the 48 V input after unplugging.")
    p.rows(["conn", "caps"], ["sw", "tp"])
