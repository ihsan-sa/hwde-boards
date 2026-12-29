"""Power page of the ESP32-C3 sensor node, drawn by schem_draw.py."""


def draw(p):
    p.anodes(D1="2")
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
    s.pair("D4", (30, 0), ends="1 2", joined="3", kind="tvs")
    s.note("Each data wire passes through U4: pins 1 and 6 are\none wire inside, pins 3 and 4 the other.\n"
           "D1 catches spikes on the 5 V wire when a cable goes in.\nD4 guards the two CC pins from static.")

    s = p.section("limit", "3  Current limit", "Passes USB's 5 V on, and cuts it off when something is wrong.")
    u = s.ic("U6", (0, 0), left="IN - - EN - FAULT", right="OUT - - ILIM", bottom="GND EP", w=9)
    c = s.put("C8", u["IN"].left(18), "down", text="left")
    s.wire(c.start, u["IN"])
    s.power(c.start)
    a = s.put("R5", u["IN"].left(9), "down", text="left")
    m = s.wire(a.end, a.end.down(1))
    s.wire(u["EN"], u["EN"].left(3), m)
    s.put("R20", m, "down", text="left")
    s.put("R21", s.wire(u["ILIM"], u["ILIM"].right(4)), "down")
    o = s.wire(u["OUT"], u["OUT"].right(15))
    s.power(o)
    d = s.chain(o, ["R22", "C6"], gap=1)
    s.note("R21 sets the limit: 98322 / 120^1.003 = 808 mA. With the spread of U6 and R21 it is 0.71 to 0.91 A.\n"
           "From 5.4 V in, U6 holds the +5V wire at 5.4 V. Above 7.6 V in, it switches off.\n"
           "R5 and R20 empty the VBUS wire once the cable is out. U6 turns itself off under about 2.3 V,\n"
           "and starts slowly when the cable is back.\n"
           "R22 and C6 stop +5V from ringing when a cable goes in.")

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
    s.note("Charge current = 1000 V / 10 k = 100 mA, a quarter of what a\n"
           "400 mAh cell holds, each hour. D2 is lit while it charges.\n"
           "Nothing measures the cell's temperature, so use a cell\nwith its own protection board.")

    s = p.section("cell", "5  Battery socket", "One lithium cell, 3.0 to 4.2 V. Q2 cuts it off if its plug is wired backwards.")
    j = s.ic("J2", (0, 0), right="1 - - - - 2", left="3 4", w=6, says={"1": "cell +", "2": "cell -"})
    s.name(j["2"].right(1))
    plus = s.wire(j["1"], j["1"].right(21))
    s.power(j["1"].right(3))
    c = s.put("C7", j["1"].right(7), "down")
    a = s.put("R23", s.wire(j["2"], j["2"].right(11)), "down", pin="1")
    b = s.put("R24", s.wire(a.end, a.end.down(1)), "down", pin="1")
    s.wire(c.end, c.end.to_y(j["2"]))
    m = s.put("Q2", s.wire(b.end, b.end.down(1)), "down", pin="3", flip=True)
    r = s.put("R26", plus, "down", pin="1")
    g = s.wire(r.end, r.end.down(3))
    k = s.put("R8", s.wire(g, g.down(1)), "down", pin="1")
    s.wire(k.end, m["1"], route="vh")
    t = s.put("Q3", s.wire(g, g.right(8)), "down", pin="3", flip=True)
    e = s.put("R9", s.wire(t["1"], t["1"].right(3)), "right", pin="2")
    s.put("R25", s.wire(t["1"].right(3), t["1"].right(3).down(1)), "down", pin="1")
    s.note("Right way round: the cell switches Q2 on through R26 and R8.\n"
           "Backwards: Q3 switches on and holds Q2 off.\n"
           "R23 and R24 limit the current until Q2 is off. C7 slows the first edge.\n"
           "Not sure to be caught: a backwards cell under 2 V.")

    s = p.section("path", "6  Switch-over", "Runs the board from USB or the cell, whichever is higher.")
    u = s.ic("U7", (0, 0), left="VIN1 - VIN2 - ON", right="VOUT - ST", bottom="GND", w=9)
    s.power(s.wire(u["VIN1"], u["VIN1"].left(9)))
    s.power(s.wire(u["VIN2"], u["VIN2"].left(4)))
    s.note("With USB in, U2 charges the cell and\nnothing else draws from it. U7 lets neither\nsupply feed the other.")

    s = p.section("ldo", "7  3.3 V regulator", "Up to 600 mA. Uses about 2 uA itself.")
    u = s.ic("U3", (0, 0), left="1 - 3", right="5 - 4", bottom="2", w=8)
    c = s.put("C3", s.wire(u["VIN"], u["VIN"].left(8)), "down", text="left")
    s.power(c.start)
    s.wire(u["EN"], u["EN"].left(2), u["EN"].left(2).to_y(u["VIN"]))
    c = s.put("C4", s.wire(u["VOUT"], u["VOUT"].right(6)), "down")
    s.power(c.start)
    vb = [3.0 + 0.05 * i for i in range(25)]
    drop = lambda i: i * (R_CELL + 0.31 / 0.6)
    s.plot([(vb, [min(3.3, v - drop(0.1)) for v in vb], "100 mA"), (vb, [min(3.3, v - drop(0.45)) for v in vb], "450 mA")],
           x="Cell voltage, V", y="Supply, V", title="3.3 V supply on battery, typical", size=(16, 7), side="right", ylim=(2.6, 3.4))
    s.note("450 mA is the module sending plus 100 mA for\nthe Qwiic socket. The supply then sags once\nthe cell is under 3.7 V.\nThe module works down to 3.0 V.")

    s = p.section("sense", "8  Battery reading", "Half the cell voltage, for the module to measure.")
    d = s.chain((0, 0), ["R6", "R7"], gap=2)
    m = d[0].end.down(1)
    c = s.put("C5", s.wire(m, m.right(7)), "down")
    s.label(s.wire(m.right(7), m.right(12)), "right")
    s.note("4.2 V reads as 2.1 V. The two 1 M resistors\ntake only 2.1 uA from the cell. C5 holds the\nvoltage still while the module measures.")
    p.rows(["usb", "esd", "limit"], ["charge", "cell", "path"], ["ldo", "sense", "flags"])


# from the cell to the regulator: R23 and R24, Q2, and U7 (typical, datasheets)
R_CELL = 0.2 + 0.03 + 0.04
