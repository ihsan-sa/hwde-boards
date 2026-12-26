"""Data page of the LUMINA par driver, drawn by schem_draw.py."""


def draw(p):
    p.title("Data", "One wire brings the brightness of every light in the chain. This board takes the first four values and sends the rest on.")

    s = p.section("din", "1  Data in", "R10 and two diodes protect the input if 24 V is wired to it by mistake.")
    a = s.put("R10", (0, 0), "down", text="right", pin="1")
    i = s.wire(a.start, a.start.left(4))
    s.put("R12", i, "down", text="left")
    s.label(s.wire(i, i.left(2)), "left")
    n = s.wire(a.end, a.end.down(2), a.end.down(2).right(26))
    s.put("D5", n, "up")
    s.put("D6", n, "down")
    s.name(n.left(20))
    j = s.ic("JP1", n.right(17).up(1), left="1 - 3", right="- 2", w=8, says={"1": "from J1", "3": "RS-485", "2": "to U2"})
    s.wire(n, n.right(14), n.right(14).to_y(j["1"]), j["1"])
    s.label(s.wire(j["3"], j["3"].left(1)), "left")
    s.label(s.wire(j["2"], j["2"].right(1)), "right")
    s.note("With 28 V on the data wire: (28 V - 4.94 V - 0.7 V) / 5.6k = 4.0 mA. D5 takes it to the 5 V supply.\n"
           "JP1 is a solder jumper. As made, pads 1 and 2 are joined. For RS-485, cut that and join 2 and 3.")

    s = p.section("dec", "2  Clean-up and decoder", "U2 sharpens the signal. U3 takes this light's four values and turns each into on and off pulses.")
    u = s.ic("U2", (0, 0), left="1 - - 3", right="6 - - 4", top="5", bottom="2", w=9)
    s.label(s.wire(u["1"], u["1"].left(2)), "left")
    s.label(s.wire(u["3"], u["3"].left(2)), "left")
    s.label(s.wire(u["4"], u["4"].right(2)), "right")
    t = u["5"].up(4)
    s.put("C10", s.wire(u["5"], t, t.left(7)), "down", text="left")
    s.power(t)
    w = s.ic("U3", (27, 0), left="6 - - 5", right="1 2 3 8", top="7", bottom="4", w=9)
    s.wire(u["6"], w["6"])
    m = u["6"].right(2)
    s.put("TP3", m, "up")
    s.name(m.right(8))
    s.label(s.wire(w["5"], w["5"].left(2)), "left")
    t = w["7"].up(4)
    s.put("C11", s.wire(w["7"], t, t.left(7)), "down", text="left")
    s.power(t)
    x = w["1"].right(6)
    prev = None
    for k, (r, pin) in enumerate((("R14", "1"), ("R15", "2"), ("R16", "3"), ("R17", "8"))):
        c = w[pin].right(4 + 6 * k)
        s.wire(w[pin], c)
        q = s.put(r, s.wire(c, c.to_y(w["1"]).up(3)), "up", pin="2")
        s.label(s.wire(c, w[pin].right(29)), "right")
        if prev:
            s.wire(prev, q.end)
        prev = q.end
        if k == 0:
            s.power(q.end)
    s.note("U3 is a WS2814C. In WLED, pick SK6812 RGBW as the LED type. U3's outputs only pull low, so R14 to R17 hold each wire high when U3 is silent.")

    s = p.section("gate", "3  Drive to the four colours", "U4 and U5 make each pulse strong enough for the shunt transistors.")
    x = 0
    for ref, cap, pins in (("U4", "C12", (("1", "6", "TP5"), ("3", "4", "TP6"))), ("U5", "C13", (("1", "6", "TP7"), ("3", "4", "TP8")))):
        u = s.ic(ref, (x, 0), left="1 - - - 3", right="6 - - - 4", top="5", bottom="2", w=9)
        t = u["5"].up(4)
        s.put(cap, s.wire(u["5"], t, t.left(7)), "down", text="left")
        s.power(t)
        for i, o, tp in pins:
            s.label(s.wire(u[i], u[i].left(2)), "left")
            m = s.wire(u[o], u[o].right(4))
            s.put(tp, m, "up")
            s.label(s.wire(m, m.right(9)), "right")
        x += 35
    s.table([("U3 output", "PWM wire", "Shunt transistor", "LED"), ("pulls low", "low", "off", "lit"), ("lets go", "high", "on", "dark")])

    s = p.section("dout", "5  Data out", "Sends the rest of the data to the next light, and survives 24 V wired to it by mistake.")
    a = s.put("R11", (0, 0), "right", text="above", pin="1")
    s.label(s.wire(a.start, a.start.left(6)), "left")
    n = s.wire(a.end, a.end.right(13))
    s.put("D7", n, "down", kind="zener", anode="2")
    s.name(a.end.right(7))
    b = s.put("R18", s.wire(n, n.right(10)), "right", text="above", pin="1")
    f = s.put("F2", s.wire(b.end, b.end.right(20)), "right", text="above", pin="1")
    s.name(b.end.right(7))
    m = s.wire(f.end, f.end.right(9))
    s.put("TP4", m, "up")
    s.label(s.wire(m, m.right(2)), "right")
    s.note("With 28 V on the wire, D7 holds its side near 7 V: (28 V - 7 V) / (33 + 3.6 ohm) = 0.57 A. F2 then heats up and cuts it to a few mA.\n"
           "3.6 ohm is F2 cold, and 7 V is about what D7 does at this current: both are from the design notes. To reset F2, take the power off for a few seconds.")

    s = p.section("rs", "4  RS-485 input, not fitted", "For long data cables. A red cross is a part that isn't on the board.")
    j = s.ic("J5", (0, 0), right="1 - - 2", w=6, says={"1": "A", "2": "B"})
    u = s.ic("U6", (27, 0), left="6 - - 7", right="1 - 2 3 4", top="8", bottom="5", w=9)
    s.wire(j["1"], u["6"])
    s.wire(j["2"], u["7"])
    s.put("R13", j["1"].right(6), "down")
    s.name(j["1"].right(1))
    s.name(j["2"].right(1))
    s.label(s.wire(u["1"], u["1"].right(2)), "right")
    g = u["2"].right(2)
    s.wire(u["2"], g, g.to_y(u["4"]), u["4"])
    s.wire(u["3"], g.to_y(u["3"]))
    s.power(s.wire(g.to_y(u["4"]), g.to_y(u["4"]).down(1)))
    t = u["8"].up(4)
    s.put("C14", s.wire(u["8"], t, t.left(7)), "down", text="left")
    s.power(t)
    p.rows(["din", "dec"], ["gate", "rs"], ["dout"])
