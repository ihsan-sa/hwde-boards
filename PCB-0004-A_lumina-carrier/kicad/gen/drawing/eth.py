"""Ethernet page of the LUMINA carrier, drawn by schem_draw.py."""


def draw(p):
    p.title("Ethernet", "U10 runs the whole network connection. The controller only sends and reads data over SPI.")

    s = p.section("esd", "1  Static protection", "Sits at the socket.")
    s.ic("D10", (0, 0), left="4 6 - 3 1", right="5", bottom="2", w=16)
    s.note("Each data wire touches one pin of D10 on\nits way from the socket to U10. D10 adds\nonly 0.55 pF, so the signal isn't harmed.")

    s = p.section("phy", "3  Network chip", "100 Mbit Ethernet, and its own TCP/IP. Pins with a cross must stay open, or have their own pull-up inside.")
    u = s.ic("U10", (0, 0), left="2 1 - 6 5 - - 10 - 20 - 22 - 30 - 31 - 7 12 13 18 46 47",
             right="33 35 34 32 - 36 37 - 25 27 - 24 26 - 43 44 45 - 38 39 40 41 42", top="4 8 11 15 17 21 28", bottom="3 9 14 16 19 29 48 23", w=20)
    a = u["4"].up(2)
    s.wire(u["4"], a, a.to_x(u["28"]), u["28"])
    for n in ("8", "11", "15", "17", "21"):
        s.wire(u[n], u[n].up(2))
    s.power(u["15"].up(2))
    for pin, r, far in (("10", "R30", 29), ("20", "C32", 17), ("22", "C33", 5)):
        s.put(r, s.wire(u[pin], u[pin].left(far)), "down", text="left")
        s.name(u[pin].left(4))
    s.note("R30 sets how strongly U10 drives the cable, so it is a 1% part. C32 and C33 are the two capacitors U10's own supplies need.\n"
           "Pins 43 to 45 open: U10 picks speed and duplex by itself.")

    s = p.section("xtal", "2  Clock", "25 MHz.")
    y = s.put("Y10", (0, 0), "right", pin="1")
    a = s.wire(y["1"], y["1"].left(6))
    s.put("C30", a, "down", text="left")
    b = s.wire(y["3"], y["3"].right(6))
    s.put("C31", b, "down")
    q = s.put("R36", s.wire(b, b.up(5)), "up")
    r = s.put("R35", q.end.left(9), "left", text="above", pin="2")
    s.wire(q.end, r.start)
    s.wire(r.end, a.to_y(r.end), a)
    s.label(s.wire(q.end, q.end.right(3)), "right")
    s.label(s.wire(a, a.left(3)), "left")
    s.note("The crystal wants 18 pF. The board itself adds\nabout 4.5 pF: 2 x (18 - 4.5) = 27 pF each.\nR35 makes sure it starts. R36 is there to\nturn the drive down if needed.")

    s = p.section("spi", "4  Wires to the controller", "SPI, run at 20 MHz. U10 is sure to work up to 33 MHz.")
    for y, r in ((0, "R31"), (5, "R32")):
        q = s.put(r, (0, y), "right", text="above")
        s.label(s.wire(q.start, q.start.left(1)), "left")
        s.label(s.wire(q.end, q.end.right(1)), "right")
    for x, r in ((19, "R33"), (31, "R34")):
        q = s.put(r, (x, 0), "down")
        s.label(s.wire(q.end, q.end.down(1)), "right")
    s.note("R31 and R32 soften the edges, and sit at the controller.\nR33 keeps U10 unselected while the controller starts,\nwhen its pin drops low for a moment.\nR34 keeps U10 out of reset.")

    s = p.section("dec", "5  Supply capacitors", "One 100 nF at each of U10's seven supply pins, and C36 for all of them.")
    c = s.bank((0, 0), ["C36", "C34", "C35", "C37", "C38", "C39", "C40", "C41"])
    s.power(c[0].start)
    s.note("U10 draws about 132 mA while it sends.")
    p.rows([("esd", "xtal"), "phy"], ["spi", "dec"])
