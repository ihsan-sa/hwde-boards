"""Flash pulse page of the LUMINA flash driver, drawn by schem_draw.py."""

FULL = 5 * 255 / 256 * 330 / 11530
LIFT = 5 * 1 / 2001


def channel(p, key, n, title, says, x):
    """One channel. x holds the part numbers and net names that differ."""
    s = p.section(key, title, says)
    u = s.ic(x["u"][0], (0, 0), left=x["u"][1], right=x["u"][2], w=7, unit=x["u"][3], **x["sup"])
    if n == 1:
        t = s.wire(u["8"], u["8"].up(2))
        s.power(t)
        s.put("C70", s.wire(t, t.right(7)), "down")
        s.power(u["4"])
    plus, minus, out = x["pins"]
    s.label(s.wire(u[plus], u[plus].left(4)), "left")
    a = s.wire(u[out], u[out].right(4))
    s.name(u[out].right(0.5))
    top = s.put(x["npn"], s.wire(a, a.up(3), a.up(3).right(1)), "down", pin="B", kind="npn")
    bot = s.put(x["pnp"], s.wire(a, a.down(5), a.down(5).right(1)), "down", pin="B", kind="pnp")
    s.power(top["C"])
    s.power(bot["C"])
    m = top["E"].down(1)
    m = s.wire(top["E"], top["E"].to_y(a))
    s.wire(m, bot["E"])
    e = s.wire(m, m.right(5))
    s.name(m.right(0.5))
    s.put(x["load"], e, "down")
    r = s.put(x["r47"], s.wire(e, e.right(6)), "right", text="above")
    o = s.wire(r.end, r.end.right(6))
    s.name(r.end.right(2.5))
    r = s.put(x["r22"], s.wire(o, o.right(5)), "right", text="above")
    g = s.wire(r.end, r.end.right(5))
    s.name(r.end.right(2.5))
    s.put(x["pull"], g, "down")
    h = s.wire(g, g.right(8))
    if x["tp"][0]:
        s.put(x["tp"][0], h, "up")
    q = s.put(x["fet"], s.wire(h, h.right(5)), "down", pin="G", kind="nmos")
    k = s.wire(q["D"], q["D"].up(3))
    s.label(s.wire(k, k.left(2)), "left")
    s.put(x["tp"][1], s.wire(k, k.right(3)), "up")
    c = s.put(x["sn"][0], s.wire(k, k.right(15)), "right", text="above")
    s.name(c.end.right(3.5))
    c = s.put(x["sn"][1], s.wire(c.end, c.end.right(7.5)), "right", text="below")
    s.power(s.wire(c.end, c.end.right(3)))
    b = s.wire(q["S"], q["S"].down(2))
    s.put(x["shunt"], b, "down")
    s.name(b.right(1))
    if x["tp"][2]:
        s.put(x["tp"][2], s.wire(b, b.right(9)), "up")
    # the way back to the op-amp
    fb = u[minus].down(10)
    s.wire(u[minus], u[minus].left(3), u[minus].left(3).to_y(fb))
    f = u[minus].left(3).to_y(fb)
    end = fb.to_x(b.left(5))
    r = s.put(x["r1k"], s.wire(f, fb.to_x(b.left(8))), "right", text="above")
    s.wire(r.end, r.end.to_x(b.left(3)), b.left(3), b)
    s.name(f.right(12))
    z = s.chain(o, x["comp"], "down", gap=2)
    s.wire(z[1].end, z[1].end.to_y(f))
    # what holds the light off
    j = s.wire(f, f.down(4))
    r = s.put(x["hold"][1], s.wire(j, j.right(6)), "right", text="above")
    s.name(r.end.right(3.5))
    d = s.put(x["hold"][0], s.wire(r.end, r.end.right(11)), "right", text="above", pin="K")
    v = s.wire(d.end, d.end.right(4))
    s.label(s.wire(v, v.right(2)), "right")
    w = s.wire(j, j.down(4), j.down(4).right(6))
    c = s.put(x["kick"][1], w, "right", text="above")
    s.name(c.end.right(3.5))
    r = s.put(x["kick"][0], s.wire(c.end, c.end.right(11)), "right", text="above")
    s.wire(r.end, r.end.to_x(v), v)
    w = j.down(4)
    r = s.put(x["lift"], s.wire(w, w.down(4), w.down(4).right(6)), "right", text="above")
    s.power(s.wire(r.end, r.end.right(6)))
    return s


def draw(p):
    p.title("Flash pulse", "Two equal circuits share the current of the flash LED: 7 A each, 14 A together.")
    s = channel(p, "one", 1, "1  Current through Q20", "U20 opens Q20 until R20 carries the current that REF_G asks for.",
                dict(u=("U20", "3 - - 2", "- 1", 1), sup=dict(top="8", bottom="4"), pins=("3", "2", "1"), npn="Q27", pnp="Q28", load="R117",
                     r47="R115", r22="R22", pull="R24", tp=("TP33", "TP34", "TP31"), fet="Q20", sn=("R76", "C78"), shunt="R20", r1k="R26",
                     comp=["C71", "C75"], lift="R28", hold=("D70", "R72"), kick=("R74", "C73")))
    s.note(f"R20: 7.0 A x 20 mohm = 140 mV. At full brightness REF_G is {FULL * 1e3:.1f} mV. R28 through R26 takes off 5 V x 1k / 2M = {LIFT * 1e3:.1f} mV, so ({FULL * 1e3:.1f} mV - {LIFT * 1e3:.1f} mV) / 20 mohm = {(FULL - LIFT) / 0.02:.1f} A.\n"
           "Q27 and Q28 drive Q20's gate, which needs more current than U20 has. C71 and C75 slow the loop down so it stays steady. R76 and C78 soften the jump when the LED turns off.")
    channel(p, "two", 2, "2  Current through Q21", "The same circuit again, with the other half of U20.",
            dict(u=("U20", "5 - - 6", "- 7", 2), sup={}, pins=("5", "6", "7"), npn="Q29", pnp="Q30", load="R118",
                 r47="R116", r22="R23", pull="R25", tp=(None, "TP35", "TP32"), fet="Q21", sn=("C79", "R77"), shunt="R21", r1k="R27",
                 comp=["C72", "C76"], lift="R29", hold=("D71", "R73"), kick=("R75", "C74")))

    s = p.section("ref", "3  Brightness", "From the data page.")
    r = s.put("R70", (0, 0), "right", text="above")
    s.label(s.wire(r.start, r.start.left(1)), "left")
    x = s.wire(r.end, r.end.right(4))
    s.put("C77", x, "down")
    y = s.wire(x, x.right(7))
    s.put("TP30", y, "up")
    s.label(s.wire(y, y.right(5)), "right")

    s = p.section("off", "4  Off switch", "RUN low forces both currents to zero.")
    q = s.put("Q22", (0, 0), "down", pin="D")
    s.label(s.wire(q["G"], q["G"].left(1)), "left")
    r = s.put("R71", q["D"].up(1), "up", text="left")
    s.wire(q["D"], r.start)
    s.power(r.end)
    s.label(s.wire(r.start, r.start.right(3)), "right")

    s.note(f"R71 then feeds R72 and R73 through D70 and D71:\n(12 V - 0.6 V) / (5.6k + 4.3k / 2) = {11.4 / 7.75:.2f} mA, half to each.\nThat puts {11.4 / 7.75 / 2:.2f} V on FB1 and FB2. REF_G is never\nover {FULL:.2f} V, so U20 keeps Q20 and Q21 off.")

    s = p.section("led", "5  LED connector", "The LED and its heat sensor sit off this board.")
    j = s.ic("J3", (0, 0), right="1 2 3 4 - 6 7 - 8 9 - 5 - 10", w=12, says={"1": "LED +", "2": "LED +", "3": "LED +", "4": "LED +", "6": "LED - of Q20", "7": "LED - of Q20",
                                                                      "8": "LED - of Q21", "9": "LED - of Q21", "5": "heat sensor", "10": "ground"})
    b = j["1"].right(3)
    for n in "1234":
        s.wire(j[n], b.to_y(j[n]))
    s.wire(b, b.to_y(j["4"]))
    s.power(b)
    for m, n in ("67", "89"):
        x = j[m].right(1)
        s.wire(j[m], x, x.to_y(j[n]), j[n])
        s.label(s.wire(x, x.right(2)), "right")
    s.label(s.wire(j["5"], j["5"].right(1)), "right")
    s.power(j["10"])
    s.note("Four LEDs in series. Both returns go to the same LED -.\nEach pin may carry 7 A in 16 or 18 AWG wire (Molex PS-5556-001),\nso the four LED + pins carry 28 A.")
    p.rows([("one", "two"), ("ref", "off", "led")])
