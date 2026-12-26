"""How the sensing sheet is drawn: schem_draw.py runs draw(p). The nets come from the sheet itself."""


def draw(p):
    p.title("Sensing", "Turns motor currents, voltages and temperature into signals between 0 and 3.3 V for the microcontroller.")

    s = p.section("amp", "1  Phase currents", "Each shunt's small voltage, made 20 times bigger.")
    for i, x in enumerate("ABC"):
        u = s.ic(f"U50{i + 1}", (i * 44, 0), left="IN+ - - IN-", right="- OUT", top="VS REF1", bottom="GND REF2 NC", w=9)
        s.label(u["IN+"], "left")
        s.label(u["IN-"], "left")
        t = u["VS"].up(4)
        s.wire(u["VS"], t)
        s.power(t)
        s.wire(u["REF1"], u["REF1"].to_y(t.y), t)
        c = s.put(f"C51{i + 1}", u["REF1"].to_y(t.y).right(7), "down")
        s.wire(u["REF1"].to_y(t.y), c.start)
        r = s.put(f"R50{i + 1}", u["OUT"].right(6), "right")
        s.wire(u["OUT"], r.start)
        c = s.put(f"C50{i + 1}", r.end.right(2), "down")
        s.wire(r.end, c.start, c.start.right(3))
        s.label(c.start.right(3))
    s.plot([([-27.5, 27.5], [0.0, 3.3], "")], x="Phase current, A", y="ISENSE_x, V", title="1.65 V + current x 3 mohm x 20",
           size=(18, 9), ylim=(0, 3.3), points=[(20, 2.85, "20 A peak")])
    s.note("REF1 on 3.3 V and REF2 on ground put zero current\nin the middle, at 1.65 V, so both directions fit.\n"
           "Full scale is 1.65 V / 60 mV per A = 27 A.", "Zero in the middle", side="right")
    s.note("100 ohm x 2.2 nF = 0.22 us.\nIt sits after the amplifier: resistors at its\ninputs would spoil the accuracy.", "Filter", side="right")

    s = p.section("volts", "2  Motor and supply voltages", "Divided by 16, so they fit the microcontroller.")
    for i, (a, b, c) in enumerate((("R510", "R511", "C521"), ("R512", "R513", "C522"), ("R514", "R515", "C523"), ("R516", "R517", "C524"))):
        r = s.chain((i * 20, 0), [a, b], gap=2)
        if i < 3:
            s.label(r[0].start, "left")
        else:
            s.power(r[0].start)
        m = r[0].end.down(1)
        c = s.put(c, m.right(6), "down")
        s.wire(m, c.start)
        s.label(c.start)
    s.table([("Voltage in", "Signal, / 16"), ("10 V", "0.63 V"), ("24 V", "1.50 V"), ("28 V", "1.75 V"),
             ("45 V, a spike", "2.81 V")], side="right")
    s.note("Phase filter: 9.4k x 2.2 nF = 21 us, 7.7 kHz. It follows a coasting motor.\n"
           "Supply filter: 9.4k x 100 nF = 0.9 ms. The supply moves slowly.")

    s = p.section("temp", "3  Board temperature", "RT501 sits beside the MOSFETs.")
    r = s.put("R518", (0, 0), "down")
    t = s.put("RT501", r.end.down(2), "down", kind="r")
    s.power(r.start)
    s.power(t.end)
    s.wire(r.end, t.start)
    m = r.end.down(1)
    c = s.put("C525", m.right(15), "down")
    s.wire(m, c.start)
    s.label(c.start)
    s.table([("Temperature", "NTC"), ("25 C", "1.65 V"), ("80 C", "0.48 V"), ("100 C", "0.31 V")], side="right")
    p.rows(["amp"], ["volts", "temp"])
