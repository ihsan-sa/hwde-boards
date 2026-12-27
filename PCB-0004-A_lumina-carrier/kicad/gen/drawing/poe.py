"""Network socket and PoE page of the LUMINA carrier, drawn by schem_draw.py."""


def draw(p):
    p.title("Network socket and PoE", "Data and 48 V power arrive on one cable. U1 asks the network switch for the power, then lets it in gently.")

    s = p.section("jack", "1  Network socket", "The magnetics and two lights are inside the socket.")
    j = s.ic("J1", (0, 0), right="1 2 3 6 - 4 5 - 11 12 13 14 - - 15 16 - - 17 18 - - 19 20", left="7 8 9 10", w=16)
    s.wire(j["4"], j["4"].right(2), j["4"].right(2).to_y(j["5"]), j["5"])
    s.power(s.wire(j["4"].right(2), j["4"].right(9)))
    for pin, r in (("15", "R8"), ("17", "R7")):
        q = s.put(r, s.wire(j[pin], j[pin].right(9)), "right", text="above")
        s.name(j[pin].right(1))
        s.power(s.wire(q.end, q.end.right(5)))
    s.wire(j["19"], j["19"].right(2), j["19"].right(2).to_y(j["20"]), j["20"])
    a = j["19"].right(9)
    s.wire(j["19"], a)
    s.name(j["19"].right(3))
    s.put("R6", a, "down")
    s.put("C3", s.wire(a, a.right(11)), "down")
    s.note("R7 and R8 give each light about 4 mA. The network chip lights them by pulling low.\n"
           "R6 slowly drains static from the metal shell. C3 passes noise to ground.")

    s = p.section("bridge", "2  Polarity bridges", "The switch may send power on either pair group, either way round.")
    for y, d in ((0, "D2"), (14, "D3")):
        u = s.bridge(d, (0, y), ac="1 2", dc="3 4")
        s.power(s.wire(u["3"], u["3"].right(9)))
        s.power(s.wire(u["4"], u["4"].right(9)), side="down")
    s.note("D2 takes power from the data pairs, D3 from the\nspare pairs. The one with no power blocks.\nThe other loses about 1.4 V in two diodes.")

    s = p.section("clamp", "3  Spike clamp", "Sits before the PoE chip.")
    d = s.put("D1", (0, 0), "down", pin="2", kind="zener", anode="1")
    c = s.put("C1", s.wire(d.start, d.start.right(15)), "down")
    s.power(d.start)
    s.power(d.end, side="down")
    s.power(c.end, side="down")
    s.note("D1 takes spikes from the cable.\nThe PoE standard asks for 50 to\n120 nF here: C1 is 100 nF.")

    s = p.section("pd", "4  PoE chip", "Talks to the switch with resistors, then closes its own switch from V48_RTN to GND.")
    u = s.ic("U1", (0, 0), left="1 - - - - - - - - - 2 - 3 - - 4 9", right="5 - - 6 - - - 7 - - - 8", w=12)
    v = u["1"].left(16)
    s.wire(u["1"], v)
    s.power(v)
    c = s.chain(v, ["R1", "R2"], gap=2)
    s.label(c[0].end.down(1), "left")
    s.wire(c[1].end, c[1].end.to_y(u["2"]), u["2"])
    s.name(u["2"].left(5))
    s.power(s.put("R3", s.wire(u["3"], u["3"].left(8)), "down", text="left").end, side="down")
    s.name(u["3"].left(4))
    s.wire(u["4"], u["4"].left(2), u["4"].left(2).to_y(u["9"]), u["9"])
    s.power(u["9"].left(2), side="down")
    m = u["7"].right(9)
    s.wire(u["7"], m)
    s.name(u["7"].right(1))
    q = s.put("R4", m, "up", text="right")
    q = s.put("R5", s.wire(m, m.right(8)), "right", text="below")
    s.label(s.wire(q.end, q.end.right(1)), "right")
    q = s.put("R9", s.wire(u["8"], u["8"].right(7)), "right", text="above")
    s.name(u["8"].right(1))
    s.power(s.wire(q.end, q.end.right(2)))
    s.table([("Step", "What happens"),
             ("Detect", "The switch looks for about 25k. R1 + R2 = 24.2k"),
             ("Class", "U1 puts about 2.5 V on R3. 2.5 V / 90.9R = 27.5 mA"),
             ("Start", "U1 fills the store with 140 mA. CDB is low, so U20 waits"),
             ("Run", "CDB lets go, and the 12 V buck starts")])
    s.note("R3 at 90.9R asks for Class 3, 12.95 W here.\nFor Class 4, 25.5 W, fit 63.4R.\n\nT2P goes low when the switch offers Class 4\npower. With Class 3 it stays high.\n\nTying DEN_TAP to V48_RTN turns PoE off.\n\nR9 ties APD low: this board has no\nother supply.", side="right")

    s = p.section("bulk", "5  48 V store", "Feeds the 12 V buck and the 48 V switch.")
    c = s.bank((0, 0), ["C2", "C4", "C5", "C6"])
    s.power(c[0].start)
    s.note("With C50, C51, C61 and C62 on the 12 V buck page the\nstore is 45 uF. At 140 mA it fills to 48 V in\n45 uF x 48 V / 140 mA = 15 ms.")
    p.rows(["jack", ("bridge", "clamp")], ["pd", "bulk"])
