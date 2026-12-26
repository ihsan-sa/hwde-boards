"""Output network page of the 20 MHz amplifier, drawn by schem_draw.py."""


from math import log10, pi


def gain(f):
    """Output over switch voltage at f MHz, from the values drawn, 30 nH of copper and 46 pF of copper."""
    w = 2 * pi * f * 1e6
    load = 1 / (1 / 50 + 1j * w * 521e-12)
    z = 1j * w * (164e-9 + 30e-9 + 110e-9) + 1 / (1j * w * 419e-12) + load
    return 20 * log10(abs(load / z))


def draw(p):
    p.title("Output network", "Turns the pulses on SW into a clean 20 MHz sine and fits the switch to a 50 ohm load.")

    s = p.section("ser", "1  Series coil and capacitors, L301 and C_s", "Passes 20 MHz and blocks DC and the higher harmonics.")
    l = s.put("L301", (0, 0), "right", pin="SW")
    s.label(l.start, "left")
    c = s.bank(l.end.right(6), ["C301", "C302", "C303", "C304", "C305", "C306"], pitch=11)
    d = s.bank(c[0].start.down(5), ["C307", "C320", "C308", "C309", "C321"], pitch=11)
    s.wire(l.end, c[0].start)
    s.name(l.end.right(2))
    s.wire(c[0].start.left(1), d[0].start.left(1), d[0].start)
    s.wire(c[-1].end, c[-1].end.to_y(d[-1].end.y), d[-1].end)
    s.label(c[-1].end.to_y(d[-1].end.y), "right")

    s = p.section("mat", "3  Matching coil and capacitors, L302 and C_m", "Makes the 50 ohm load look like about 4 ohm to the switch.")
    l = s.put("L302", (0, 0), "right", pin="TANK_B")
    s.label(l.start, "left")
    c = s.bank(l.end.right(6), ["C310", "C311", "C312", "C313", "C314", "C315"])
    d = s.bank(c[0].start.down(6.5), ["C316", "C317", "C319", "C318", "C322", "C323"])
    s.wire(l.end, c[0].start)
    s.name(l.end.right(2))
    s.wire(c[0].start.left(1), d[0].start.left(1), d[0].start)
    s.power(c[2].end)
    s.power(d[2].end)
    s.label(c[-1].start, "right")

    s = p.section("out", "4  Output", "To a 50 ohm load.")
    j = s.ic("J301", (0, 0), left="5", bottom="1 2 3 4", w=6)
    s.label(j["5"], "left")

    s = p.section("plot", "2  What gets through")
    f = [10 + 0.5 * i for i in range(141)]
    g0 = gain(20)
    s.plot([(f, [gain(x) - g0 for x in f], "")], x="Frequency, MHz", y="Level against 20 MHz, dB",
           title="Worked out from the values here", size=(17, 8))

    s = p.section("why", "5  Why these values")
    s.note("7 x 56 + 27 = 419 pF fitted. The sum for a perfect circuit gives 518 pF.\n"
           "Fewer are fitted on purpose: the copper between the coils and capacitors\n"
           "adds about 30 nH (estimated), and less capacitance cancels it.", "Series capacitors C_s")
    s.note("8 x 56 + 27 = 475 pF fitted, and the copper of RFOUT adds about 46 pF.\n"
           "475 + 46 = 521 pF, close to the 530 pF the match needs.", "Matching capacitors C_m")
    s.note("L301 (3 turns) and L302 (2 turns) are spirals in the board's copper, not parts\n"
           "to buy. Keep metal away from them. TANK_A reaches about 156 V at full\n"
           "power, the highest on the board: don't touch it while it runs.", "Coils and high voltage")
    s.note("Many small capacitors share the current, so each one stays cool.\n"
           "C308, C309, C318, C321, C322 and C323 are empty pads, kept for tuning.", "Why so many")
    p.rows(["ser", "plot"], ["mat", "out"], ["why"])
