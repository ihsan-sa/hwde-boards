"""LED drivers page of the LUMINA colour light board, drawn by schem_draw.py."""


def channel(p, i, colour):
    n = 300 + 20 * i
    r = lambda k, d: f"{k}{n + d}"
    s = p.section(f"ch{i}", f"{i + 1}  {colour}", f"Channel {i}, dimmed by PWM{i}.")
    u = s.ic(r("U", 1), (0, 0), left="8 - - 7 6 - 9 - 10 2 - - - - - - 1", right="4 - - 5", bottom="3 11", w=10)
    a = u["8"].left(5)
    s.wire(u["8"], a)
    s.power(a)
    q = s.put(r("R", 1), a, "down", text="left")
    s.wire(q.end, u["7"])
    s.wire(u["7"].left(2), u["7"].left(2).to_y(u["6"]), u["6"])
    s.label(s.wire(u["9"], u["9"].left(2)), "left")

    v = u["2"].left(5)
    s.wire(u["2"], v)
    s.name(v)
    s.wire(u["10"], u["10"].left(2), u["10"].left(2).to_y(u["2"]))
    f = v.to_y(u["1"])
    q = s.put(r("R", 6), s.wire(v, v.down(4)), "down", text="right")
    s.wire(q.end, u["1"])
    s.put(r("C", 6), s.wire(v, v.left(4)), "down", text="left")
    s.put(r("C", 4), q.end, "down", text="left")
    q = s.put(r("R", 5), s.wire(q.end, q.end.left(5)), "left", text="above")
    s.label(q.end, "left")

    b = u["4"].right(3)
    s.wire(u["4"], b)
    s.name(u["4"])
    c = s.put(r("C", 5), b, "down")
    s.wire(c.end, u["5"])
    d = s.put(r("D", 2), s.wire(b, b.right(5)), "right", pin="1", text="above")
    s.label(s.wire(d.end, d.end.right(7)), "right")
    k = u["5"].right(2)
    s.wire(u["5"], k)
    s.put(r("D", 1), k, "down")
    m = s.wire(k, k.right(13.5))
    g = s.chain(m, [r("C", 3), r("R", 4)], gap=1)
    l = s.put(r("L", 1), s.wire(m, m.right(3)), "right", text="above")
    o = s.wire(l.end, l.end.right(5))
    s.label(s.wire(o, o.right(4)), "right")
    t = s.put(r("Q", 1), s.wire(o, o.down(10)), "down", pin="D")
    h = s.wire(t["G"], t["G"].left(4))
    s.put(r("R", 3), h, "down", text="left")
    w = s.put(r("R", 2), s.wire(h, h.left(2)), "left", text="above")
    s.label(w.end, "left")

    for d, k in ((10, 2), (17, 1)):
        s.put(r("C", k), u["8"].right(14).down(d), "down")
    return s


def draw(p):
    p.title("LED drivers", "Four equal circuits, one for each colour. Each keeps a set current in its coil, and a transistor steers it past the LEDs to dim them.")
    for i, colour in enumerate(("Red", "Green", "Blue", "White")):
        channel(p, i, colour)
    s = p.section("how", "How one channel works", "Part numbers are for red. Add 20 for each next colour.")
    s.note("The chip switches SW to 12 V until the current in R301 reaches the peak. Then it switches off for a set time, and D301 carries the coil's current.\n"
           "SHUNT0 high turns Q301 on. The current then goes through Q301 to ground, and the LEDs are dark. The coil's current keeps going.\n"
           "There is no capacitor across the LEDs. Q301 would have to empty it each time it dims.\n"
           "C303 and R304 have a red cross: they aren't fitted. They are there in case SW rings.", title="What happens")
    s.table([("What", "Sum", "Where the numbers come from"),
             ("Peak current", "0.240 V / 0.75 ohm = 320 mA", "0.240 V: datasheet, IADJ on VCC"),
             ("Off time, LEDs lit", "7.5k x 470 pF x ln(6.35 / 5.35) = 0.60 us", "7.5k: R305 and R306 in parallel. 6.35 V: from 6.8 V LEDs and 5 V VCC. Trips at 1.0 V"),
             ("Ripple", "(6.8 V + 0.4 V) x 0.60 us / 47 uH = 93 mA", "0.4 V: about what D301 drops"),
             ("Average current", "320 mA - 93 mA / 2 = 274 mA", ""),
             ("LEDs dark", "COFF heads for 5 V x 10k / 40k = 1.25 V", "Must be above the 1.0 V trip. With 47k for R306 it would be 0.88 V and never trip"),
             ("SW speed", "about 0.7 MHz", "12 V in, 6.8 V LEDs")], title="Sums", side="right")
    p.rows(["ch0", "ch1"], ["ch2", "ch3"], ["how"])
