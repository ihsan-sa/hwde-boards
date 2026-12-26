"""How the microcontroller sheet is drawn: schem_draw.py runs draw(p). The nets come from the sheet itself."""


def draw(p):
    p.title("Microcontroller", "Reads the currents and the rotor position, then sets the six gate signals.")

    s = p.section("sup", "1  Supply pins", "One 100 nF for each 3.3 V pin, and a filtered supply for the converters.")
    u = s.ic("U601", (0, 0), left="1 24 36 48 - - - - 21 20", right="23 35 47 19", w=12)
    for n in ("1", "24", "36", "48"):
        s.wire(u[n], u[n].left(2))
    s.wire(u["1"].left(2), u["48"].left(2))
    c = s.bank(u["1"].left(35), ["C604", "C601", "C602", "C603"])
    s.wire(c[-1].start, u["1"].left(2))
    s.power(c[0].start)
    s.wire(u["20"], u["20"].left(2), u["21"].left(2), u["21"])
    c = s.bank(u["21"].left(35), ["C605", "C607", "C608", "C606"])
    s.wire(c[-1].start, u["21"].left(2))
    s.label(s.wire(c[0].start, c[0].start.left(2)), "left")
    for n in ("23", "35", "47", "19"):
        s.wire(u[n], u[n].right(2))
    s.power(s.wire(u["23"].right(2), u["19"].right(2), u["19"].right(2).down(1)))

    s = p.section("adc", "2  Measurements", "Currents, voltages and temperature from the sensing page.")
    u = s.ic("U601", (0, 0), left="PA1 PA7 PB0 - PA2 PA3 PA4 - PA0 PB1", w=12)
    for n in "PA1 PA7 PB0 PA2 PA3 PA4 PA0 PB1".split():
        s.label(u[n], "left")
    s.note("PA1, PA7 and PB0 also reach\ncomparators inside the chip.\nFirmware can use them to stop\nall six gate signals at once\n"
           "when a current gets too high.", "Overcurrent stop", side="right")

    s = p.section("dig", "3  Motor control and sensors", "Connectors on the left, gate driver on the right.")
    u = s.ic("U601", (0, 0), left="PB6 PB7 - PA15 PB3 PA11 - PB4 PB5 PB9", right="PA8 PB13 PA9 PB14 PA10 PB15", w=16)
    for n in "PB6 PB7 PA15 PB3 PA11 PB4 PB5 PB9".split():
        s.label(u[n], "left")
    for n in "PA8 PB13 PA9 PB14 PA10 PB15".split():
        s.label(u[n], "right")
    s.note("One timer makes all six gate signals, so they stay in step.")

    s = p.section("prog", "4  Programming and reset", "A standard 10-pin plug for a debug cable.")
    j = s.ic("J601", (0, 0), right="1 - 2 4 10 - 6 7 8", bottom="3 5 9", w=9)
    s.power(s.wire(j["1"], j["1"].right(3)))
    for n in "678":
        s.nc(j[n])
    u = s.ic("U601", j["2"].right(28), left="PA13 PA14 PG10-NRST", w=9, pin="PA13")
    for a, b in (("2", "PA13"), ("4", "PA14"), ("10", "PG10-NRST")):
        s.wire(j[a], u[b])
        s.name(j[a].right(2))
    c = s.put("C609", j["10"].right(11), "down")
    w = s.put("SW601", j["10"].right(20), "down")

    s = p.section("btn", "5  Button and start-up", "SW602 is free for the firmware.")
    u = s.ic("U601", (0, 0), left="PC13 - - - - - - PB8-BOOT0", w=11)
    c = s.put("C610", u["PC13"].left(8), "down")
    w = s.put("SW602", u["PC13"].left(18), "down")
    s.wire(u["PC13"], c.start, w.start)
    s.name(u["PC13"].left(5))
    r = s.put("R601", u["PB8-BOOT0"].left(8), "down")
    s.wire(u["PB8-BOOT0"], r.start)
    s.name(u["PB8-BOOT0"].left(5))
    s.note("R601 holds BOOT0 low,\nso the chip starts its own\nfirmware and not the\nbuilt-in loader.\n\n"
           "SW602 has no resistor:\nswitch on the pull-up\ninside PC13.", side="right")

    s = p.section("led", "6  Lights", "Green: 3.3 V is on. Yellow: status. Red: fault.")
    g = s.chain((0, 0), ["R602", "D601"], gap=1)
    s.power(g[0].start)
    u = s.ic("U601", (10, 0), right="PB11 - - PB12", w=8)
    for n, x, y, r, d in (("PB11", 17, 4, "R603", "D602"), ("PB12", 7, 1, "R604", "D603")):
        q = s.chain(u[n].right(x).down(y), [r, d], gap=1)
        s.wire(u[n], u[n].right(x), q[0].start)
        s.name(u[n].right(1))
    s.note("A high pin turns its light on.")

    s = p.section("nc", "7  Unused pins", "Left open. The chip runs from its internal clock.")
    u = s.ic("U601", (0, 0), left="PC14-OSC32_IN PC15-OSC32_OUT PF0-OSC_IN PF1-OSC_OUT PA5", right="PA6 PA12 PB2 PB10", w=20)
    for n in "PC14-OSC32_IN PC15-OSC32_OUT PF0-OSC_IN PF1-OSC_OUT PA5 PA6 PA12 PB2 PB10".split():
        s.nc(u[n])
    p.rows(["sup", "adc"], ["dig", "prog"], ["btn", "led", "nc"])
