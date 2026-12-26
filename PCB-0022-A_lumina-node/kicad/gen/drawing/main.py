"""Controller and USB page of the Wi-Fi light controller, drawn by schem_draw.py."""


def draw(p):
    p.title("Controller and USB", "The ESP32 module that runs WLED, and the USB port that programs it.")

    s = p.section("usb", "1  USB-C socket", "For programming and messages. The lights don't run from it.")
    j = s.ic("J2", (0, 0), right="A4B9 B4A9 - A5 B5 - A6 B6 - A7 B7 - A8 B8 - A1B12 B1A12", left="1 2 3 4", w=8)
    a = s.wire(j["CC1"], j["CC1"].right(3))
    s.put("R22", s.wire(a, a.right(13)), "down")
    s.name(j["CC1"].right(1))
    b = s.wire(j["CC2"], j["CC2"].right(3))
    s.put("R23", s.wire(b, b.right(6)), "down")
    s.name(j["CC2"].right(1))
    s.power(s.put("C23", (38, 0.5), "down").start)
    s.note("R22 and R23 tell the port that a device is plugged in.\nEach CC pin needs its own, as the plug fits both ways.\nPins 1 to 4 are the metal shell.")

    s = p.section("esd", "2  Static protection", "Sits at the socket.")
    s.ic("U5", (0, 0), left="1 - 3", right="6 - 4", top="5", bottom="2", w=8)
    s.note("Each data wire passes through U5:\npins 1 and 6 are one wire inside,\npins 3 and 4 the other.")

    s = p.section("uart", "3  USB to serial", "Turns USB into the serial port the module is programmed through.")
    u = s.ic("U6", (0, 0), left="16 4 - 5 6 - 7 8 15", right="2 - 3 - 13 14 - 9 10 11 12", bottom="1", w=12)
    c = s.bank(u["16"].left(22), ["C24", "C25"])
    s.wire(c[-1].start, u["16"])
    s.wire(u["4"], u["4"].left(2), u["4"].left(2).to_y(u["16"]))
    s.power(c[0].start)
    for pin, r, side in (("2", "R26", "above"), ("3", "R27", "below")):
        q = s.put(r, s.wire(u[pin], u[pin].right(7)), "right", text=side)
        s.name(u[pin].right(1))
        s.label(s.wire(q.end, q.end.right(1)), "right")
    s.note("CH_TXD goes to the module's receive pin and CH_RXD comes from its send pin.\nR26 and R27 limit the current if only one side has power.")

    s = p.section("auto", "7  Automatic reset", "Lets the computer start the module in program mode, with no buttons.")
    for y, q, r in ((0, "Q2", "R24"), (12, "Q3", "R25")):
        t = s.put(q, (0, y), "down", pin="3")
        s.label(s.wire(t["3"], t["3"].up(1)), "right")
        b = s.put(r, t["1"].left(4), "left", pin="2", text="above")
        s.wire(t["1"], b.start)
        s.label(s.wire(b.end, b.end.left(1)), "left")
        s.label(s.wire(t["2"], t["2"].down(1)), "right")
    s.table([("DTR", "RTS", "The module"), ("high", "low", "EN low: held in reset"), ("low", "high", "IO0 low: program mode"),
             ("same", "same", "Runs, or is left alone")], side="right")

    s = p.section("mod", "4  ESP32 module", "Wi-Fi, with its antenna and 4 MB of flash inside. Pins with a cross have nothing behind them.")
    u = s.ic("U1", (0, 0), left="2 - 3 25 - 34 35 - 4 5 6 7 12 13 14 16 23 24", right="8 9 10 11 - 27 28 - 31 - 26 29 30 33 36 37 17 18 19 20 21 22 32",
             bottom="1 15 38 39", w=20)
    c = s.bank(u["2"].left(24), ["C20", "C21"])
    s.wire(c[-1].start, u["2"])
    s.power(c[0].start)
    s.note("IO32, IO33, IO25 and IO26 dim the four channels.\nIO16 and IO17 send the pixel data. Set these pins in WLED.")

    s = p.section("reset", "5  Reset", "Hold to stop, let go to start.")
    r = s.put("R20", (0, 0), "down")
    m = s.wire(r.end, r.end.down(1))
    s.put("SW1", m, "down", text="left")
    s.put("C22", s.wire(m, m.right(5)), "down")
    s.label(s.wire(m.right(5), m.right(8)), "right")
    s.note("10 k x 1 uF = 10 ms: the module\nstarts once 3.3 V is steady.")

    s = p.section("boot", "6  Program mode", "Hold BOOT and tap RESET.")
    r = s.put("R21", (0, 0), "down")
    m = s.wire(r.end, r.end.down(1))
    s.put("SW2", m, "down")
    s.label(m, "right")
    s.note("IO0 high at start: run WLED.\nIO0 low at start: load a program.")

    s = p.section("light", "8  Status light", "On when IO19 is high.")
    c = s.chain((0, 0), ["R28", "D21"], gap=1)
    s.label(c[0].start, "right")
    s.note("330 R sets about 4 mA.")
    p.rows(["usb", "esd", "uart"], ["mod", ("reset", "boot"), ("auto", "light")])
