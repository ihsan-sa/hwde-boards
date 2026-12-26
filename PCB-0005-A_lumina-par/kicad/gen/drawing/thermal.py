"""Temperature page of the LUMINA colour light board, drawn by schem_draw.py."""

import math


def draw(p):
    p.title("Temperature", "Two sensors. The carrier reads both, and four comparators stop the light without any program.")

    s = p.section("led", "1  Sensor on the LEDs", "The sensor is on the LED plate, on the cable from J5.")
    r = s.put("R403", (0, 0), "down")
    n = s.wire(r.end, r.end.down(2))
    s.label(s.wire(n, n.left(3)), "left")
    q = s.put("R402", s.wire(n, n.right(5)), "right", text="above")
    e = s.wire(q.end, q.end.right(3))
    s.put("C402", e, "down")
    s.label(s.wire(e, e.right(2)), "right")
    d = n.down(8)
    s.wire(n, d)
    q = s.put("R413", s.wire(d, d.right(5)), "right", text="above")
    e = s.wire(q.end, q.end.right(3))
    k = s.put("D401", s.wire(e, e.down(1)), "down", pin="2")
    s.power(s.wire(k.end, k.end.down(1)), side="down")
    s.label(s.wire(e, e.right(2)), "right")
    s.note("At 25 C the sensor is 10k: 3.3 V x 10k / 20k = 1.65 V.\nHotter gives a lower voltage.\nD401 stops CMP_LED from going much above 3.3 V.")

    s = p.section("brd", "2  Sensor on this board", "RT401 is on the hottest copper, by the drivers.")
    r = s.put("R401", (0, 0), "down")
    n = s.wire(r.end, r.end.down(2))
    t = s.put("RT401", s.wire(n, n.down(10)), "down")
    q = s.put("R404", s.wire(n, n.right(8)), "right", text="above")
    e = s.wire(q.end, q.end.right(3))
    s.put("C403", e, "down")
    s.label(s.wire(e, e.right(2)), "right")
    d = n.down(8)
    q = s.put("R415", s.wire(d, d.right(8)), "right", text="above")
    s.label(s.wire(q.end, q.end.right(3)), "right")

    s = p.section("ref", "3  Trip levels", "One chain of resistors sets three levels.")
    c = s.put("R405", (0, 0), "down")
    s.power(c.start)
    a = s.wire(c.end, c.end.down(1))
    for r in ("R406", "R407"):
        s.label(s.wire(a, a.right(9)), "right")
        c = s.put(r, s.wire(a, a.down(1)), "down")
        a = s.wire(c.end, c.end.down(1))
    s.label(s.wire(a, a.right(9)), "right")
    s.chain(s.wire(a, a.down(1)), ["R408", "R416"], gap=0.5)
    s.table([("Level", "With FAULT high", "Trips when"),
             ("VREF_OPEN", "3.05 V", "the sensor is unplugged"),
             ("VREF_EHOT", "0.43 V", "the LEDs are at 90 C"),
             ("VREF_HOT2", "0.31 V", "this board is at 110 C")])
    s.note("R410 pulls VREF_OPEN up a little, so the levels\nare a bit above what the chain alone would give.")

    s = p.section("cmp", "4  Comparators", "Each output is open or pulls FAULT low. Any one of them stops all four colours.")
    y = 0
    for unit, (lp, ln, out, says) in enumerate((("7", "6", "1", "LEDs too hot"), ("5", "4", "2", "LED sensor unplugged"),
                                                ("9", "8", "14", "This board too hot"), ("11", "10", "13", "LED sensor shorted")), 1):
        kw = dict(top="3", bottom="12") if unit == 1 else {}
        u = s.ic("U401", (0, y), left=f"{lp} {ln}", right=out, unit=unit, w=9, h=4 if unit == 1 else 3, **kw)
        s.label(u[lp], "left")
        s.label(u[ln], "left")
        if unit == 1:
            c = s.put("C401", s.wire(u["3"], u["3"].up(4), u["3"].up(4).left(4)), "down", text="left")
            s.power(u["3"].up(4))
            bus = u[out].right(13)
            s.wire(u[out], bus)
            top = bus
        else:
            s.wire(u[out], bus.to_y(u[out]))
        s.text(u[out].right(1.5).down(0.6), says)
        last = bus.to_y(u[out])
        y += 10.5 if unit == 1 else 6.5
    s.wire(top, last)
    s.label(s.wire(last, last.right(2)), "right")

    s = p.section("hys", "5  No flicker at the limit", "Once FAULT is low, these move the levels, so it must cool down before the light comes back.")
    a = s.chain((0, 0), ["R409", "R411"], "right", gap=7, text="above")
    s.label(a[0].start, "left")
    s.label(s.wire(a[1].end, a[1].end.right(2)), "right")
    b = s.chain((0, 5), ["R412", "R414"], "right", gap=7, text="above")
    s.label(b[0].start, "left")
    s.label(s.wire(b[1].end, b[1].end.right(2)), "right")
    c = s.put("R410", (0, 10), "right", text="above", pin="1")
    s.label(c.start, "left")
    s.label(s.wire(c.end, c.end.right(2)), "right")
    s.table([("What", "Stops at", "Runs again at"),
             ("LEDs", "90 C", "81 C"), ("This board", "110 C", "93 C"), ("Sensor unplugged", "reads below -22 C", "reads above -4 C")])
    s.note("Worked out for a 10k sensor with B = 3950, and with FAULT pulled up by\nR207 here and by 10k on the carrier.")

    s = p.section("graph", "6  What the sensor voltage says", "Hotter gives a lower voltage. The light stops outside the two limits.")
    temps = list(range(-40, 131, 5))
    volts = [3.3 * r / (r + 1e4) for r in (1e4 * math.exp(3950 * (1 / (c + 273.15) - 1 / 298.15)) for c in temps)]
    at = lambda c: 3.3 / (1 + math.exp(-3950 * (1 / (c + 273.15) - 1 / 298.15)))
    s.plot([(temps, volts, "sensor")], x="temperature, C", y="sensor voltage, V", size=(84, 26),
           points=[(-22, at(-22), "reads as unplugged"), (25, at(25), "25 C: 1.65 V"), (90, at(90), "LEDs stop at 90 C"), (110, at(110), "board stops at 110 C")])
    p.rows(["led", "brd", "ref", "cmp"], ["hys", "graph"])
