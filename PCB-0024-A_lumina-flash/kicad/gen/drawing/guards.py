"""Guards page of the LUMINA flash driver, drawn by schem_draw.py."""

import math

THR = 5 * 10 / (5.6 + 0.33 + 10)
CAP = 23.2 * -math.log(1 - THR / 5)
UP = (5 / 22 + 5 / 1010) / (1 / 22 + 1 / 15.6 + 1 / 1010)
LO = (5 / 22) / (1 / 22 + 1 / 15.6 + 1 / 1000)
TRIP = (5 / 100) / (1 / 100 + 1 / 16.8 + 1 / 430)
BACK = (5 / 100 + 5 / 440) / (1 / 100 + 1 / 16.8 + 1 / 440)
B = 3434


def temp(v):
    return 1 / (1 / 298.15 + math.log(v / (5 - v)) / B) - 273.15


def draw(p):
    p.title("Guards", "Hardware that can stop a flash whatever the controller's program does. Any guard can pull RUN low, and RUN low forces the LED current to zero.")

    s = p.section("time", "1  Timers", "U21 sets how long a flash lasts, and checks that data still arrives.")
    u = s.ic("U21", (0, 0), left="2 - 1 - 3 - - 10 - 9 - 11", right="15 - - 14 - 13 4 12 5 7 - - 6", top="16", bottom="8", w=10)
    for n in ("2", "1", "10"):
        s.label(s.wire(u[n], u[n].left(1)), "left")
    for n, d in (("3", 2), ("9", 2), ("11", 5)):
        s.power(s.wire(u[n], u[n].left(d)))
    t = s.wire(u["16"], u["16"].up(3))
    s.power(t)
    s.put("C84", s.wire(t, t.left(8)), "down")
    s.power(u["8"])
    a = s.wire(u["13"], u["13"].right(9))
    s.put("TP40", a, "up")
    s.label(s.wire(a, a.right(4)), "right")
    for n in ("4", "12"):
        s.label(s.wire(u[n], u[n].right(1)), "right")
    for hot, cold, cap in (("15", "14", "C80"), ("7", "6", "C81")):
        a = s.wire(u[hot], u[hot].right(5))
        s.name(u[hot].right(0.5))
        c = s.put(cap, a, "down")
        s.wire(c.end, c.end.to_y(u[cold]), u[cold])
        s.name(u[cold].right(0.5))
        if hot == "15":
            for j, r in enumerate(("R80", "R81", "R82")):
                x = s.wire(a, a.right(12 * j)) if j else a
                s.power(s.put(r, x, "up").end)
        else:
            r = s.put("R83", s.wire(a, a.right(16)), "right", text="above")
            s.power(s.wire(r.end, r.end.right(7)))
    s.note("Flash: 0.45 x 220k x 100 nF = 9.9 ms. R81 in place of R80 gives 1 ms, R82 gives 19 ms.\n"
           "Data check: 0.45 x 147k x 1 uF = 66 ms after the last data, NQ2 goes high and the flash stops. 0.45: datasheet, at 5 V.")

    s = p.section("hold", "2  Slower flashing", "Close JP1 to keep flashes half a second apart.")
    u = s.ic("U22", (0, 0), left="2 - - 1 - - 3", right="7 - - 6 - - 5", top="8", bottom="4", w=9)
    s.label(s.wire(u["2"], u["2"].left(1)), "left")
    for n, d in (("1", 2), ("3", 5)):
        s.power(s.wire(u[n], u[n].left(d)))
    t = s.wire(u["8"], u["8"].up(4))
    s.power(t)
    s.put("C85", s.wire(t, t.left(7)), "down")
    s.power(u["4"])
    a = s.wire(u["7"], u["7"].right(11))
    s.name(u["7"].right(0.5))
    c = s.put("C82", a, "down")
    s.wire(c.end, c.end.to_y(u["6"]), u["6"])
    s.name(u["6"].right(0.5))
    r = s.chain(a, ["R100", "R84"], "up", gap=2)
    s.power(r[1].end)
    j = s.put("JP1", s.wire(u["5"], u["5"].right(7)), "right", text="below")
    s.name(u["5"].right(0.5))
    a = s.wire(j.end, j.end.right(4))
    s.put("R85", a, "down")
    s.label(s.wire(a, a.right(4)), "right")
    s.note("(430k + 100k) x 1 uF = 530 ms. While HOLD is high, U21 ignores FIRE.")

    s = p.section("full", "6  Full charge", "U24 stops the charger here.")
    r = s.chain((0, 0), ["R90", "R91", "R92"], "down", gap=2, text="left")
    s.power(r[0].start)
    s.power(r[2].end)
    a = s.wire(r[1].start, r[1].start.right(3))
    s.label(s.wire(a, a.up(3), a.up(3).right(1)), "right")
    h = s.put("R93", a, "down", text="right")
    s.label(s.wire(h.end, h.end.down(1), h.end.down(1).right(1)), "right")
    s.note(f"REG_TH: {UP:.2f} V charging, {LO:.2f} V when full.\nBANK_DIV is BANK / 11, so charging\nstops at {UP * 11:.1f} V and starts at {LO * 11:.1f} V.")

    s = p.section("cmp", "5  When a flash may run", "Each output of U24 pulls its line low when its - input is above its + input.")
    u = s.ic("U24", (0, 0), left="4 5 - 6 7 - 8 9 - 10 11", right="2 - - 1 - - 14 - - 13", top="3", bottom="12", w=14,
             says={"4": "- one-shot", "5": "+", "6": "- on time", "7": "+", "8": "- data check", "9": "+", "10": "- charge", "11": "+",
                   "2": "low: no flash asked", "1": "low: on too long", "14": "low: no data", "13": "low: full"})
    for n in ("4", "6", "8", "10"):
        s.label(s.wire(u[n], u[n].left(1)), "left")
    for n in ("5", "7", "9", "11"):
        s.label(s.wire(u[n], u[n].left(6)), "left")
    x = u["2"].right(3)
    for n in ("2", "1", "14"):
        s.wire(u[n], x.to_y(u[n]))
    s.wire(x, x.to_y(u["14"]))
    s.label(s.wire(x, x.right(2)), "right")
    s.label(s.wire(u["13"], u["13"].right(1)), "right")
    t = s.wire(u["3"], u["3"].up(2))
    s.power(t)
    s.put("C87", s.wire(t, t.left(10)), "down")
    s.power(u["12"])
    r = s.chain((27.5, -2), ["R88", "R87", "R89"], "down", gap=2)
    s.power(r[0].start)
    s.label(s.wire(r[2].start, r[2].start.right(2)), "right")
    s.power(r[2].end)

    s = p.section("cap", "3  Longest flash", "C83 fills while the LED is on.")
    r = s.put("R78", (0, 0), "right", text="above")
    a = s.wire(r.start, r.start.left(3))
    s.label(s.wire(a, a.left(1)), "left")
    b = s.wire(r.end, r.end.right(3))
    d = s.put("D80", s.wire(a, a.down(3), a.down(3).right(3)), "right", text="below", pin="K")
    s.wire(d.end, d.end.to_x(b), b)
    x = s.wire(b, b.right(3))
    s.put("C83", x, "down")
    s.label(s.wire(x, x.right(3)), "right")
    s.note(f"232k x 100 nF x ln(5 / (5 - {THR:.2f})) = {CAP:.1f} ms, then U24 stops\nthe flash. D80 empties C83 afterwards.\nTHR: 5 V x 10k / (5.6k + 330 + 10k) = {THR:.2f} V.")

    s = p.section("sense", "4  Heat sensors", "One sits next to the LEDs, and RT1 next to Q20 and Q21.")
    for k, (r, c) in enumerate((("R95", "C88"), ("R94", "C89"))):
        q = s.put(r, (14 * k, 0), "down")
        s.power(q.start)
        a = q.end
        if k:
            s.put("RT1", a, "down", text="right")
        a = s.wire(a, a.right(12 if k else 3))
        s.put(c, a, "down", text="right")
        s.label(s.wire(a, a.right(2)), "right")

    s = p.section("run", "7  RUN", "High only while a flash is allowed.")
    q = [s.put(n, (20 * i, 0), "down", pin="D") for i, n in enumerate(("Q24", "Q25", "Q26"))]
    for t, r in zip(q, ("R79", "R103", "R108")):
        g = s.wire(t["G"], t["G"].left(2))
        s.power(s.put(r, g, "up", text="left").end)
        g2 = s.wire(g, g.down(2))
        s.label(s.wire(g2, g2.left(1)), "left")
    a = q[0]["D"].up(7)
    for t in q:
        s.wire(t["D"], t["D"].to_y(a))
    e = q[2]["D"].to_y(a)
    s.wire(a, e)
    s.power(s.put("R86", a, "up").end)
    b = s.wire(e, e.right(3))
    s.put("TP41", b, "up")
    s.label(s.wire(b, b.right(3)), "right")

    s = p.section("heat", "8  Too hot, or unplugged", "U23 compares each sensor with two limits.")
    u = s.ic("U23", (0, 0), left="6 7 - 4 5 - 8 9 - 10 11", right="1 - - 2 - - 14 - - 13", top="3", bottom="12", w=13,
             says={"6": "- LEDs", "7": "+", "4": "-", "5": "+ LEDs", "8": "- board", "9": "+", "10": "- board", "11": "+",
                   "1": "high: hot", "2": "high: unplugged", "14": "high: hot", "13": "low: no sensor"})
    for n in ("6", "5", "8", "10"):
        s.label(s.wire(u[n], u[n].left(1)), "left")
    for n in ("7", "4", "9", "11"):
        s.label(s.wire(u[n], u[n].left(6)), "left")
    for n in ("1", "14", "13"):
        s.label(s.wire(u[n], u[n].right(1)), "right")
    a = s.wire(u["2"], u["2"].right(1))
    s.put("TP42", a, "down")
    s.label(s.wire(a, a.right(2)), "right")
    t = s.wire(u["3"], u["3"].up(2))
    s.power(t)
    s.put("C86", s.wire(t, t.left(10)), "down")
    s.power(u["12"])

    s = p.section("lim", "9  Limits", "What U23 compares the sensors with.")
    x = 0
    for top, m1, m2, h in (("R96", "R97", "R101", "R102"), ("R104", "R105", "R106", "R107")):
        r = s.chain((x, 0), [top, m1, m2], "down", gap=2, text="left")
        s.power(r[0].start)
        s.power(r[2].end)
        a = s.wire(r[1].start, r[1].start.right(5.5))
        s.label(s.wire(a, a.up(3), a.up(3).right(1)), "right")
        q = s.put(h, a, "down", text="right")
        s.label(s.wire(q.end, q.end.down(1), q.end.down(1).right(1)), "right")
        x += 23
    r = s.chain((x - 2, 0), ["R98", "R99"], "down", gap=2)
    s.power(r[0].start)
    s.power(r[1].end)
    s.label(s.wire(r[1].start, r[1].start.right(2)), "right")
    s.note(f"TH_E and TH_B: {TRIP:.2f} V. Once hot, R102 or R107 lifts them to {BACK:.2f} V. TH_OPEN: 5 V x 1M / 1.1M = {5 / 1.1:.2f} V.\n"
           f"For these sensors (10k, B = 3434): hot at {temp(TRIP):.0f} C, cool again at {temp(BACK):.0f} C. Below {temp(5 / 1.1):.0f} C a sensor counts as unplugged.")

    p.rows(["time", "hold", ("cap", "sense")], ["cmp", "full", "run"], ["heat", "lim"])
