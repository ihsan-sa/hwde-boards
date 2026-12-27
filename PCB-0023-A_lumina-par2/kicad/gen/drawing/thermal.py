"""Temperature page of the LUMINA par driver, drawn by schem_draw.py."""

import math

VCC = 0.765 * (1 + 120 / 22)


def sensor(s, at, top, shunt, cap, ser, hys, ntc=None):
    """One sensor: pull-up, shunt, filter, then the feedback pair that gives two trip points."""
    r = s.put(top, at, "down")
    s.power(r.start)
    n = s.wire(r.end, r.end.down(2))
    s.put(shunt, n.right(8), "down")
    s.put(cap, n.right(18), "down")
    e = s.wire(n, n.right(18))
    s.name(n.right(2))
    q = s.put(ser, s.wire(e, e.right(9)), "right", text="above", pin="1")
    m = s.wire(q.end, q.end.right(2))
    s.label(s.wire(m, m.right(2)), "right")
    h = s.put(hys, s.wire(m, m.down(2)), "down", pin="1")
    s.label(s.wire(h.end, h.end.down(1), h.end.down(1).right(1)), "right")
    return n


def draw(p):
    p.title("Temperature", "Two sensors and four comparators. Any one of them turns all four LED drivers off.")

    s = p.section("led", "1  Sensor on the LED", "J4 goes to a 10k sensor next to the LED.")
    n = sensor(s, (0, 0), "R60", "R61", "C62", "R62", "R63")
    j = s.ic("J4", n.left(13), right="1 - 2", w=7, says={"1": "sensor", "2": "ground"})
    s.wire(j["1"], n)
    s.power(s.wire(j["2"], j["2"].right(1), j["2"].right(1).down(1)))
    s.note("At 25 C: 4.94 V x 8.25k / (22k + 8.25k) = 1.35 V. The 8.25k is the 10k sensor and R61 in parallel. Hotter gives a lower voltage.")

    s = p.section("brd", "2  Sensor on this board", "RT1 is next to the drivers.")
    n = sensor(s, (0, 0), "R64", "R65", "C63", "R66", "R67")
    s.put("RT1", n, "down", pin="1", text="left")
    s.note("At 25 C: 4.94 V x 8.25k / (30k + 8.25k) = 1.06 V. R64 is bigger than R60\nbecause RT1's resistance falls more slowly.")

    s = p.section("ref", "3  Trip levels", "Two dividers from 5 V.")
    for x, a, b in ((0, "R68", "R69"), (13, "R70", "R71")):
        c = s.put(a, (x, 0), "down")
        s.power(c.start)
        n = s.wire(c.end, c.end.down(2))
        s.put(b, n, "down")
        if a == "R70":
            n = s.wire(n, n.right(10))
            h = s.put("R74", n, "down", pin="1")
            s.label(s.wire(h.end, h.end.down(1), h.end.down(1).right(1)), "right")
        s.label(s.wire(n, n.right(2)), "right")
    s.note("HOT_REF: 4.94 V x 1k / 16k = 0.31 V\nOPEN_REF: 4.94 V x 56k / 103k = 2.68 V while the drivers run.\n"
           "R74 takes it down to 2.56 V once EN_DRV is low, so a sensor\nnear the limit can't switch the light on and off.")

    s = p.section("cmp", "5  Comparators", "An output lets go, or pulls EN_DRV low.")
    y = 0
    bus = top = None
    for ref, cap, says in (("U7", "C60", ("LED too hot, or sensor shorted", "LED sensor unplugged")), ("U8", "C61", ("Board too hot", "RT1 broken off"))):
        for unit, (l, out) in enumerate((("3 2", "1"), ("5 6", "7")), 1):
            kw = dict(top="8", bottom="4") if unit == 1 else {}
            u = s.ic(ref, (0, y), left=l, right=out, unit=unit, w=8, h=4 if unit == 1 else 3, **kw)
            for q in l.split():
                s.label(u[q], "left")
            if unit == 1:
                t = u["8"].up(4)
                s.put(cap, s.wire(u["8"], t, t.left(5)), "down", text="left")
                s.power(t)
            end = u[out].right(15) if bus is None else bus.to_y(u[out])
            s.wire(u[out], end)
            if bus is None:
                bus = top = end
            s.text(u[out].right(1.5).down(0.6), says[unit - 1])
            y += 11.5 if unit == 1 else 11
    s.wire(top, end)
    s.label(s.wire(end, end.right(2)), "right")

    s = p.section("en", "4  Drivers on", "EN_DRV high lets the four driver chips run.")
    r = s.put("R72", (0, 0), "down", pin="1")
    s.power(r.start)
    n = s.wire(r.end, r.end.down(2))
    s.put("R73", n, "down")
    c = s.wire(n, n.right(12))
    s.put("C64", c, "down")
    s.label(s.wire(c, c.right(2)), "right")
    s.note("4.94 V x 10k / 20k = 2.47 V. The drivers need 1.74 V (datasheet).\n"
           "At power-up: 5k x 1 uF x ln(2.47 / 0.73) = 6 ms. By then the data\nchips have their 5 V, so the light doesn't flash.")

    s = p.section("graph", "6  What the sensor voltages say", "Below HOT_REF is too hot. Above OPEN_REF is unplugged.")
    temps = list(range(-40, 121, 5))

    def volts(c, pull, b):
        r = 1e4 * math.exp(b * (1 / (c + 273.15) - 1 / 298.15))
        r = r * 47e3 / (r + 47e3)
        return VCC * r / (r + pull)
    s.plot([(temps, [volts(c, 22e3, 3950) for c in temps], "LED sensor"), (temps, [volts(c, 30e3, 3380) for c in temps], "RT1")],
           x="temperature, C", y="voltage, V", size=(60, 24),
           points=[(-10, volts(-10, 22e3, 3950), "-10 C: reads as unplugged"), (86, volts(86, 22e3, 3950), "86 C: stops")])
    s.table([("Sensor", "Stops at", "Runs again at", "Reads as unplugged"),
             ("LED sensor", "86 C", "73 C", "below -10 C, until -7 C"), ("RT1", "86 C", "71 C", "below -32 C, until -27 C")])
    s.note("R63 and R67 move the trip point once EN_DRV is low, so it must cool down before it restarts.\nSensor curves: B = 3950 for the LED sensor (assumed), 3380 for RT1.")
    p.rows(["led", "brd"], [("ref", "en"), "cmp", "graph"])
