"""How the power stage sheet is drawn: schem_draw.py runs draw(p). The nets come from the sheet itself."""


def leg(p, i, x):
    """Half bridge of phase x, i = 0, 1 or 2."""
    s = p.section(x, f"{i + 1}  Phase {x}", "Two MOSFETs switch the motor wire between VM and ground.")
    h, l = 2 * i + 1, 2 * i + 2
    q = s.put(f"Q40{h}", (0, 0), "down", pin="D")
    top = q["D"].up(2)
    s.wire(q["D"], top)
    s.power(top)
    sw = q["S"].down(4)
    w = s.put(f"Q40{l}", sw.down(2), "down", pin="D")
    s.wire(q["S"], w["D"])
    k = w["S"].down(4)
    sh = s.put(f"R40{i + 1}", k.down(1), "down")
    s.wire(w["S"], sh.start)
    for t, n, src in ((q, h, sw), (w, l, k)):
        g = t["G"].left(4)
        r = s.put(f"R41{n}", g.left(3), "left")
        s.wire(t["G"], g, r.start)
        s.label(r.end, "left")
        d = s.put(f"R42{n}", g.down(1), "down")
        s.wire(g, d.start)
        s.wire(d.end, d.end.to_y(src.y - 1), src.up(1))
        s.name(g)
    tp = s.put(f"TP40{i + 1}", sw.right(18), "up")
    s.wire(sw, sw.right(21))
    s.label(sw.right(21))
    a = s.chain(top.right(11), [f"R43{h}", f"C43{h}"], gap=1)
    s.wire(top, a[0].start)
    s.wire(a[1].end, a[1].end.to_y(sw.y))
    b = s.chain(sw.right(11).down(1), [f"R43{l}", f"C43{l}"], gap=1)
    s.wire(sw.right(11), b[0].start)
    s.wire(b[1].end, b[1].end.to_y(k.y), k)
    s.name(k.right(2))
    e = sh.end
    for at, n, y in ((k.right(11), h, k), (e.right(11), l, e)):
        t = s.ic(f"NT40{n}", at.right(5), left="1", right="2", w=3, pin="1")
        s.wire(y, t["1"])
        s.label(t["2"])
    s.power(s.wire(e, e.down(1)))


def draw(p):
    p.title("Power stage", "Six MOSFETs turn the supply into three-phase current for the motor. Design goal: 10 A rms in each phase, 20 A peak.")
    for i, x in enumerate("ABC"):
        leg(p, i, x)

    s = p.section("caps", "4  Capacitors beside the MOSFETs", "Four at each half bridge. They carry the fast part of the current over a short path.")
    for i in range(3):
        b = s.bank((i * 38, 0), [f"C4{i * 4 + j:02d}" for j in (1, 2, 3, 4)])
        s.power(b[0].start)
        s.text((i * 38 + 5, -3), f"Phase {'ABC'[i]}")

    s = p.section("about", "5  How one phase works", "The same circuit three times.")
    s.note("The two MOSFETs take turns. The share of time the upper one is on sets the voltage on the motor wire.\n"
           "The lower one's current flows through a 3 mohm shunt (R401 to R403) and makes a small voltage across it.\n"
           "NT401 to NT406 are copper joints, no parts. They mark where the two sense traces leave the shunt.\n"
           "The 10 ohm resistors slow the gates down a little. The 10k resistors hold each MOSFET off while the driver has no power.\n"
           "R431 to R436 and C431 to C436 aren't fitted. They are places to damp ringing, if a test shows any.")
    s.table([("At 10 A rms in each phase", ""), ("Current in each MOSFET", "10 / 1.414 = 7.1 A rms"),
             ("Heat in each shunt", "7.1 x 7.1 x 3 mohm = 0.15 W"),
             ("Voltage on a shunt at 20 A peak", "20 x 3 mohm = 60 mV")], "Shunts", side="right")
    p.rows(["A", "B", "C"], ["caps"], ["about"])
