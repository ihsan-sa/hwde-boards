"""5 V supply page of the 20 MHz amplifier, drawn by schem_draw.py."""


def draw(p):
    p.title("Power input and 5 V supply", "A small buck converter feeds the gate driver from the same supply as the power stage.")

    s = p.section("in", "1  Power input", "The bench supply. Run it at 25 to 36 V.")
    j = s.ic("J101", (0, 0), right="1 - 2", w=5)
    c = s.bank(j["1"].right(5), ["C101", "C102", "C103", "C104"])
    s.wire(j["1"], c[0].start)
    s.power(c[0].start.left(2))
    s.note("C101 and C102 hold the supply steady. C103 and C104 carry\n"
           "the fast current pulses that big capacitors are too slow for.\n"
           "No fuse and no reverse protection: check the wires twice.", side="right")

    s = p.section("buck", "2  5 V buck", "LM5017: 100 V part, switches at about 560 kHz, makes 5 V.")
    u = s.ic("U101", (0, 0), left="VIN UVLO - RON RTN PAD", right="BST - SW VCC FB", w=12)
    g = s.wire(u["RTN"], u["RTN"].left(2), u["RTN"].left(2).down(1))
    s.wire(u["PAD"], g)
    s.power(g)
    c = s.put("C105", u["VIN"].left(23), "down")
    s.wire(c.start, u["VIN"])
    s.power(c.start)
    s.wire(u["UVLO"], u["UVLO"].left(2), u["UVLO"].left(2).to_y(u["VIN"].y))
    r = s.put("R103", u["VIN"].left(12), "down")
    s.wire(r.end, r.end.to_y(u["RON"].y), u["RON"])
    b = s.put("C107", u["BST"].right(6), "right")
    s.wire(u["BST"], b.start)
    sw = s.wire(u["SW"], u["SW"].right(14))
    s.wire(b.end, b.end.to_x(sw.x - 4), sw.left(4))
    s.name(u["SW"].right(1))
    s.put("C106", s.wire(u["VCC"], u["VCC"].right(3)), "down")
    coil = s.put("L101", sw, "right")
    o = s.bank(coil.end.right(6), ["C108", "C109"])
    s.wire(coil.end, o[0].start)
    s.power(o[1].start)

    s = p.section("fb", "3  Feedback", "Tells the chip how high the 5 V is, and adds the ripple it needs to switch evenly.")
    r = s.put("R104", (0, 0), "right", pin="BUCK_SW")
    s.label(s.wire(r.start, r.start.left(3)), "left")
    k = s.put("C111", r.end.right(13), "right")
    s.wire(r.end, k.start)
    s.name(r.end.right(4.5))
    c = s.put("C110", s.wire(r.end.right(4), r.end.right(4).up(1)), "up")
    s.power(c.end)
    d = s.put("R101", k.end.right(6), "up")
    e = s.put("R102", k.end.right(6), "down")
    s.wire(k.end, d.start)
    s.name(k.end.right(2))

    s = p.section("why", "4  Why these values")
    s.note("The chip holds FB at 1.225 V.\n1.225 V x (1 + 30.9k / 10k) = 5.01 V\n"
           "The added ripple lifts the average to about 5.17 V.", "Output voltage: R101 and R102")
    s.note("On time = 9e-11 x 100k / 40 V = 225 ns.\n5.01 V / 40 V / 225 ns = 557 kHz", "Switching speed: R103")
    s.note("The chip needs 25 mV of ripple on FB, in step with its switching.\n"
           "The 5 V output is too smooth for that, so R104 and C110 make a ramp\n"
           "from BUCK_SW: (40 - 5) V x 225 ns / (100k x 1 nF) = 79 mV.\n"
           "C111 passes the ramp to FB and blocks its DC level.", "Ripple: R104, C110 and C111", side="right")
    s.note("UVLO is tied to the input, so the supply starts by itself.\n"
           "C106 is 2.2 uF because the chip needs 1 uF on VCC, and a small\n"
           "ceramic loses part of its value at 7.6 V.", "The rest", side="right")
    p.rows(["in"], ["buck"], ["fb", "why"])
