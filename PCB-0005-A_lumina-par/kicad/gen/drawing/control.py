"""Signals and safety gate page of the LUMINA colour light board, drawn by schem_draw.py."""


def draw(p):
    p.title("Signals and safety gate", "The carrier's dimming signals pass one gate. ENABLE low or FAULT low makes all four colours dark.")

    s = p.section("conn", "1  Signal connector", "Plugs onto J4 of the carrier. All signals are 3.3 V.")
    s.ic("J4", (0, 0), left="2 1 6 5 - 24 23 - 17 20 - 21 19 22", right="- 3 4 9 10 14 - 7 8 11 12 13 15 16 18", w=18,
         says={"2": "dim red", "1": "dim green", "6": "dim blue", "5": "dim white", "24": "light on", "23": "low = stop",
               "17": "I2C clock", "20": "I2C data", "21": "board type", "19": "LED temp", "22": "board temp",
               **{n: "ground" for n in "3 4 9 10 14".split()}, **{n: "not used" for n in "7 8 11 12 13 15 16 18".split()}})
    s.note("As on the power connector, left and right\nare swapped against the carrier's page.")

    s = p.section("pull", "2  Safe with no carrier", "Hold each input at a safe level when nothing drives it.")
    for x, r in enumerate(("R201", "R202", "R203", "R204", "R205")):
        q = s.put(r, (x * 11, 0), "down", pin="1")
        s.label(s.wire(q.start, q.start.up(0.5)), "up")
    q = s.put("R207", (56, 0), "down", pin="2")
    s.label(s.wire(q.end, q.end.down(1)), "down")

    s = p.section("id", "4  Which board is it?", "Tells the carrier that this is the colour light.")
    q = s.put("R206", (0, 0), "down", pin="1")
    c = s.put("C204", s.wire(q.start, q.start.right(9.5)), "down", pin="1")
    s.wire(q.end, c.end)
    s.power(q.end)
    s.label(s.wire(q.start, q.start.left(2)), "left")
    s.note("The carrier has 10k to 3.3 V:\n3.3 V x 4.7k / 14.7k = 1.06 V.")

    s = p.section("ok", "3  Is it safe to run?", "EN_OK is high only when ENABLE and FAULT are both high.")
    u = s.ic("U201", (0, 0), left="1 2", right="4", top="5", bottom="3", w=9, h=3)
    s.label(u["1"], "left")
    s.label(u["2"], "left")
    s.label(u["4"], "right")
    c = s.put("C201", s.wire(u["5"], u["5"].up(2), u["5"].up(2).left(5.5)), "down", text="left")
    s.power(u["5"].up(2))

    s = p.section("nand", "6  Dimming gate", "Turns each dimming signal upside down, and holds it high when EN_OK is low.")
    u = s.ic("U202", (0, 0), left="1 2 - 4 5 - 9 10 - 12 13", right="3 - - 6 - - 8 - - 11", top="14", bottom="7", w=12)
    k = u["2"].left(9)
    for n in ("2", "5", "10", "13"):
        s.wire(u[n], k.to_y(u[n]))
    s.wire(k, k.to_y(u["13"]))
    s.label(s.wire(k, k.left(1)), "left")
    for n in ("1", "4", "9", "12"):
        s.label(u[n], "left")
    for n in ("3", "6", "8", "11"):
        s.label(u[n], "right")
    c = s.put("C202", s.wire(u["14"], u["14"].up(3), u["14"].up(3).left(8)), "down", text="left")
    s.power(u["14"].up(3))
    s.table([("EN_OK", "PWM", "SHUNT", "LEDs"), ("high", "high", "low", "lit"), ("high", "low", "high", "dark"), ("low", "any", "high", "dark")])
    s.note("A high SHUNT turns on the transistor that takes\nthe current past the LEDs.")

    s = p.section("en", "7  Driver on and off", "EN_OK also turns the four driver chips on.")
    for i in range(4):
        q = s.put(f"R{214 + i}", (3, i * 6), "right", pin="1", text="above")
        k = s.wire(q.start, q.start.left(3))
        if i:
            s.wire(prev, k)
        else:
            s.label(s.wire(k, k.left(1)), "left")
        prev = k
        e = s.wire(q.end, q.end.right(3))
        s.put(f"R{218 + i}", e, "down")
        s.label(s.wire(e, e.right(6.5)), "right")
    s.note("The driver chip's PWM pin gives out up to 25 uA (datasheet).\nThrough 10k that is 25 uA x 10k = 0.25 V, so it stays off.\n100k would give 2.5 V and turn the driver on: it starts at 1.0 V.")

    s = p.section("mem", "5  Board memory", "4 kilobytes, for what the carrier must know about this board.")
    u = s.ic("U203", (0, 0), left="1 2 3 - 7", right="6 5", top="8", bottom="4", w=10)
    a = u["1"].left(2)
    s.wire(u["1"], a, a.to_y(u["3"]), u["3"])
    s.wire(u["2"], a.to_y(u["2"]))
    s.put("R208", s.wire(a, a.left(9)), "down", text="left")
    s.put("R209", s.wire(u["7"], u["7"].left(3)), "down", text="left")
    s.label(u["6"], "right")
    s.label(u["5"], "right")
    s.put("C203", s.wire(u["8"], u["8"].up(4), u["8"].up(4).left(4)), "down", text="left")
    s.power(u["8"].up(4))
    s.note("Address 0x50, because E0, E1 and E2 are low.\nWC low lets the carrier write to it.\nThe I2C pull-ups are on the carrier.")

    s = p.section("idle", "8  Sleep circuit, not fitted", "Would turn a driver chip off when its colour has been dark for about a millisecond. The crossed parts are not on the board. C205 is.")
    u = s.ic("U204", (0, 0), left="1 - - - - - - 3 - - - - - - 5 - - - - - - 9 11 13", right="2 - - - - - - 4 - - - - - - 6 - - - - - - 8 10 12", top="14", bottom="7", w=12)
    x = [u]
    for i, n in enumerate(("1", "3", "5", "9")):
        a = u[n].left(11.5)
        s.wire(u[n], a)
        c = s.put(f"C{210 + i}", a, "down")
        b = s.wire(a, a.left(9))
        r = s.put(f"R{210 + i}", b, "left", pin="2", text="below")
        d = b.up(2)
        s.wire(b, d)
        q = s.put(f"D{201 + i}", d, "left", pin="2", text="above")
        e = r.end.left(1)
        s.wire(r.end, e, e.to_y(d), q.end)
        s.label(e, "left")
        x += [c, r, q]
    for n in "2468":
        s.label(u[n], "right")
    g = u["11"].left(1)
    s.wire(u["11"], g, g.to_y(u["13"]), u["13"])
    s.power(s.wire(g.to_y(u["13"]), g.to_y(u["13"]).down(1)))
    c = s.put("C205", s.wire(u["14"], u["14"].up(2), u["14"].up(2).left(8)), "down", text="left")
    s.power(u["14"].up(2))
    s.note("The wait is 100k x 10 nF = 1.0 ms. The diode ends it at once when the colour lights again.\n"
           "To fit it, take R214 to R217 off first. They would work against U204.")
    p.rows(["conn", ("pull", ["ok", "id"]), "mem"], ["nand", "en", "idle"])
