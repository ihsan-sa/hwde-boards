"""Power page of the ESP32-C3 sensor node, drawn by schem_draw.py."""


def draw(p):
    p.title("Power", "USB-C in, a charger for one lithium cell, and 3.3 V for the whole board from whichever is there.")

    s = p.section("usb", "1  USB-C socket", "5 V and one pair of data wires.")
    j = s.ic("J1", (0, 0), right="A4B9 B4A9 - A5 B5 - A6 B6 - A7 B7 - A8 B8 - A1B12 B1A12", left="1 2 3 4", w=8)
    a = s.wire(j["CC1"], j["CC1"].right(3))
    r = s.put("R1", s.wire(a, a.right(15)), "down")
    s.name(j["CC1"].right(1))
    b = s.wire(j["CC2"], j["CC2"].right(3))
    q = s.put("R2", s.wire(b, b.right(8)), "down")
    s.name(j["CC2"].right(1))
    s.note("R1 and R2 tell the port that a device is plugged in.\nEach CC pin needs its own 5.1 k, as the plug fits both ways.\n"
           "Pins 1 to 4 are the metal shell.")

    s = p.section("esd", "2  Static and surge protection", "Sits at the socket, before anything else.")
    u = s.ic("U4", (0, 0), left="1 - 3", right="6 - 4", top="5", bottom="2", w=8)
    d = s.put("D1", (20, -0.5), "down", pin="1", kind="zener", anode="2")
    s.power(d.start)
    s.note("Each data wire passes through U4: pins 1 and 6 are\none wire inside, pins 3 and 4 the other.\n"
           "D1 catches spikes on the 5 V wire when a cable is plugged in.")

    s = p.section("charge", "4  Battery charger", "Charges one lithium cell to 4.20 V.")
    u = s.ic("U2", (0, 0), left="4 - 1", right="3 - 5", bottom="2", w=8)
    c = s.put("C1", s.wire(u["VDD"], u["VDD"].left(18)), "down", text="left")
    s.power(c.start)
    r = s.put("R4", u["VDD"].left(9), "down", text="left")
    d = s.put("D2", s.wire(r.end, r.end.down(1)), "down", text="left")
    s.wire(d.end, d.end.down(0).to_x(u["STAT"].left(3)), u["STAT"].left(3), u["STAT"], route="hv")
    c = s.put("C2", s.wire(u["VBAT"], u["VBAT"].right(16)), "down")
    s.power(c.start)
    r = s.put("R3", s.wire(u["PROG"], u["PROG"].right(3)), "down")
    s.note("Charge current = 1000 V / 5.1 k = 196 mA, half of what a\n"
           "400 mAh cell holds, each hour. D2 is lit while it charges.\n"
           "Nothing measures the cell's temperature, so use a cell\nwith its own protection board.")

    s = p.section("cell", "3  Battery", "One lithium cell, 3.0 to 4.2 V.")
    j = s.ic("J2", (0, 0), right="1 - 2", left="3 4", w=6)
    s.note("Pin 1 is plus. Nothing here guards\nagainst a cell plugged in backwards:\ncheck the plug first.")

    s = p.section("path", "5  Switch-over", "Picks USB when it is there, the cell when it isn't.")
    d = s.put("D3", (0, 0), "right")
    s.power(s.wire(d.start, d.start.left(3)))
    v = s.wire(d.end, d.end.right(9))
    s.power(v)
    m = d.end.right(6)
    q = s.put("Q1", s.wire(m, m.down(5), m.down(5).left(3), route="vh"), "left", pin="2", text="above")
    s.power(s.wire(q["3"], q["3"].left(9)))
    g = s.wire(q["1"], q["1"].down(1))
    s.power(s.wire(g, g.left(6)))
    s.put("R5", g, "down")
    s.note("USB in: D3 feeds the board. The 5 V on the\ngate of Q1 keeps the cell off, so U2 charges\nthe cell and nothing else.\n"
           "USB out: R5 pulls the gate low, and Q1\nconnects the cell.")

    s = p.section("ldo", "6  3.3 V regulator", "Up to 600 mA. Uses about 2 uA itself.")
    u = s.ic("U3", (0, 0), left="1 - 3", right="5 - 4", bottom="2", w=8)
    c = s.put("C3", s.wire(u["VIN"], u["VIN"].left(8)), "down", text="left")
    s.power(c.start)
    s.wire(u["EN"], u["EN"].left(2), u["EN"].left(2).to_y(u["VIN"]))
    c = s.put("C4", s.wire(u["VOUT"], u["VOUT"].right(6)), "down")
    s.power(c.start)
    vb = [3.0 + 0.05 * i for i in range(25)]
    drop = lambda i: i * (0.07 + 0.31 / 0.6)
    s.plot([(vb, [min(3.3, v - drop(0.1)) for v in vb], "100 mA"), (vb, [min(3.3, v - drop(0.45)) for v in vb], "450 mA")],
           x="Cell voltage, V", y="Supply, V", title="3.3 V supply on battery", size=(16, 7), side="right", ylim=(2.6, 3.4))
    s.note("450 mA is the module sending plus 100 mA for\nthe Qwiic socket. The supply then sags once\nthe cell is under 3.6 V.\nThe module works down to 3.0 V.")

    s = p.section("sense", "7  Battery reading", "Half the cell voltage, for the module to measure.")
    d = s.chain((0, 0), ["R6", "R7"], gap=2)
    m = d[0].end.down(1)
    c = s.put("C5", s.wire(m, m.right(7)), "down")
    s.label(s.wire(m.right(7), m.right(12)), "right")
    s.note("4.2 V reads as 2.1 V. The two 1 M resistors\ntake only 2.1 uA from the cell. C5 holds the\nvoltage still while the module measures.")
    p.rows(["usb", ("esd", "cell"), "charge"], ["path", "ldo", "sense"])
