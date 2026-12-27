"""LED drivers page of the LUMINA par driver, drawn by schem_draw.py."""

import math

VCC = 0.765 * (1 + 120 / 22)
PEAK = VCC * 1 / 4.9 / 5 / 0.25


def off_time(vo, drop=0.5):
    """Microseconds for COFF to reach 1.24 V, fed by 56k from the LED and 750k from 5 V, each through a diode."""
    r = 56e3 * 750e3 / 806e3
    v = ((vo - drop) * 750 + (VCC - drop) * 56) / 806
    return -r * 120e-12 * math.log(1 - 1.24 / v) * 1e6


def ripple(vo):
    return (vo + 0.5) * off_time(vo) / 47


def channel(p, n, colour):
    b = 100 + 20 * (n - 1)
    c = 100 + 10 * (n - 1)
    R = lambda k: f"R{b + k}"
    C = lambda k: f"C{c + k}"
    s = p.section(f"ch{n}", f"{n}  {colour}", f"Dimmed by PWM{n}.")
    u = s.ic(f"U1{n}", (0, 0), left="10 - - 9 - - 1 - 3 - - - - 2 - - - - - - 4", right="8 - - 7 - - 6", bottom="5 11", w=8)
    # supply, undervoltage stop
    x = u["10"].left(3)
    s.wire(u["10"], x)
    q = s.put(C(2), x, "down", text="left", pin="1")
    s.wire(q.end, u["9"])
    v = s.wire(x, x.left(11))
    s.power(v)
    q = s.put(R(4), s.wire(v, v.down(3)), "down", text="left")
    s.wire(q.end, u["1"])
    s.name(u["1"].left(6))
    s.put(R(5), q.end, "down", text="left")
    s.label(s.wire(u["3"], u["3"].left(1)), "left")
    # current setting
    a = u["2"].left(3)
    s.wire(u["2"], a)
    s.put(C(4), a, "down", text="left")
    e = s.wire(a, a.left(8.5))
    s.put(R(11), e, "down", text="left")
    q = s.put(R(10), s.wire(e, e.left(1)), "left", text="above", pin="2")
    s.power(q.end, side="left")
    s.name(a.right(0.5))
    # off time
    o = u["4"].left(3.5)
    s.wire(u["4"], o)
    q = s.chain(s.wire(o, o.left(2)), [R(8), f"D{18 + n}"], "left", gap=8, text="above")
    s.label(s.wire(q[-1].end, q[-1].end.left(2.5)), "left")
    k = s.wire(o, o.down(5))
    q = s.put(R(9), s.wire(k, k.left(5.5)), "left", text="below")
    s.name(q.end.left(4.5))
    q = s.put(f"D{14 + n}", s.wire(q.end, q.end.left(7.5)), "left", text="above")
    s.power(q.end, side="left")
    s.put(C(3), k, "down", text="right")
    # sense resistors and switch
    g = u["8"].right(4)
    s.wire(u["8"], g)
    r = [s.put(R(i), g.right(8.5 * i), "down") for i in range(4)]
    s.wire(g, r[-1].start)
    s.wire(u["7"], r[-1].end)
    s.name(u["7"].right(0.5))
    s.power(g)
    t = s.put(f"Q1{n}", g.to_y(u["7"]).down(1), "down", pin="S", kind="pmos")
    s.wire(g.to_y(u["7"]), t["S"])
    s.wire(u["6"], u["6"].right(1), u["6"].right(1).to_y(t["G"]), t["G"])
    w = s.wire(t["D"], t["D"].down(3))
    s.name(w.right(1))
    s.put(f"D1{n}", w, "down")
    l = s.put(f"L1{n}", s.wire(w, w.right(5)), "right", text="above", pin="1")
    m = s.wire(l.end, l.end.right(6))
    f = s.put(f"Q2{n}", s.wire(m, m.down(8)), "down", pin="D")
    h = s.wire(f["G"], f["G"].left(3))
    s.put(R(7), h, "down", text="left")
    z = s.put(R(6), s.wire(h, h.left(2)), "left", text="above")
    s.label(z.end, "left")
    y = s.wire(m, m.right(8))
    s.chain(y, [R(12), C(5)], gap=2)
    s.label(s.wire(y, y.right(3)), "right")
    for i, dx in ((1, 12), (0, 22)):
        q = s.put(C(i), g.right(dx).to_y(u["7"]).down(2.5), "down")
        s.power(q.start)


def draw(p):
    p.title("LED drivers", "Four equal circuits, one for each colour. Each keeps a set current in its coil, and a transistor steers it past the LED to dim it.")
    for n, colour in enumerate(("Red", "Green", "Blue", "White"), 1):
        channel(p, n, colour)

    s = p.section("j", "5  LED connector", "The four LEDs are off this board.")
    j = s.ic("J3", (0, 0), left="1 3 5 7", right="2 4 6 8", w=15,
             says={"1": "red +", "3": "green +", "5": "blue +", "7": "white +", "2": "red -", "4": "green -", "6": "blue -", "8": "white -"})
    for n in "1357":
        s.label(s.wire(j[n], j[n].left(1)), "left")
    b = j["2"].right(2)
    s.wire(j["2"], b, b.to_y(j["8"]), j["8"])
    for n in "46":
        s.wire(j[n], b.to_y(j[n]))
    s.power(s.wire(b.to_y(j["8"]), b.to_y(j["8"]).down(1)))

    s = p.section("how", "How one channel works", "Part numbers are for red.")
    s.note("Q11 connects the coil to 24 V until the current reaches the peak. Then it opens for a set time, and D11 carries the coil's current.\n"
           "PWM1 high turns Q21 on. The current then goes through Q21 to ground, and the LED is dark. R112 and C105 soften the jump when Q21 opens.", title="What happens")
    t = off_time(12)
    s.table([("What", "Sum", "Where the numbers come from"),
             ("Peak current", f"4.94 V x 1k / 4.9k = 1.008 V.  1.008 V / 5 / 0.25 ohm = {PEAK:.2f} A", "1/5: datasheet. 0.25 ohm: R100 to R103 in parallel"),
             ("Off time, 12 V LED", f"52.1k x 120 pF x ln(11.0 / 9.76) = {t:.2f} us", "52.1k: R108 and R109. 120 pF: C103 + 20 pF in the chip. 11.0 V: what they pull to"),
             ("Ripple, 12 V LED", f"(12 V + 0.5 V) x {t:.2f} us / 47 uH = {ripple(12):.2f} A", "0.5 V: about what a diode drops"),
             ("Average, 12 V LED", f"{PEAK:.2f} A - {ripple(12):.2f} A / 2 = {PEAK - ripple(12) / 2:.2f} A", ""),
             ("Starts, stops", "1.243 V x 130k / 10k = 16.2 V.  16.2 V - 22 uA x 120k = 13.5 V", "1.243 V and 22 uA: datasheet"),
             ("350 mA instead of 700", "Change R110 to 6.2k (LED under 3 V) or 7.5k (3 V and more)", "design notes. The values printed at R110 are older")], title="Sums")
    xs = [2 + 0.25 * i for i in range(41)]
    p.rows(["ch1", "ch2"], ["ch3", "ch4"], ["j", "how"])
