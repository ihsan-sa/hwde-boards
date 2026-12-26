"""Charger page of the LUMINA flash driver, drawn by schem_draw.py."""

import math

R = 22.6e3 * 220e3 / 242.6e3
V = (23 * 220 + 11.5 * 22.6) / 242.6
OFF = -R * 490e-12 * math.log(1 - 1.24 / V) * 1e6
PEAK = 0.248 / 0.13
RIP = 23.5 * OFF / 33


def draw(p):
    p.title("Charger", "Fills six large capacitors to 23 V between flashes, and empties them when the light is unplugged.")

    s = p.section("chg", "1  Charger", "Pushes a steady current into the flash capacitors.")
    u = s.ic("U10", (0, 0), left="10 - - - 9 - - - 1 - - 3 - - 2 - - 4", right="8 - - 7 - - 6", bottom="5 11", w=9)
    v = s.wire(u["10"], u["10"].left(17))
    s.power(v)
    r = s.put("R61", s.wire(v, v.down(3)), "down", text="left")
    s.wire(r.end, r.end.to_y(u["1"]), u["1"])
    s.name(u["1"].left(6))
    s.put("R62", r.end.to_y(u["1"]), "down", text="left")
    q = s.put("C48", s.wire(u["9"], u["9"].left(3)), "left", text="above", pin="2")
    s.label(q.end, "left")
    s.name(u["9"].left(2.5))
    s.label(s.wire(u["3"], u["3"].left(1)), "left")
    o = s.wire(u["4"], u["4"].left(8.5))
    s.put("C49", o, "down", text="right")
    a = s.wire(o, o.left(3))
    r = s.put("R64", s.wire(a, a.left(2)), "left", text="above", pin="2")
    s.power(s.wire(r.end, r.end.left(10)))
    b = s.wire(a, a.down(6))
    d = s.put("D12", s.wire(b, b.left(2)), "left", text="below")
    r = s.put("R65", s.wire(d.end, d.end.left(9)), "left", text="above", pin="2")
    s.name(d.end.left(4))
    s.power(s.wire(r.end, r.end.left(5)))
    g = s.wire(u["8"], u["8"].right(4))
    r = s.put("R60", g, "down")
    s.wire(u["7"], r.end)
    s.name(u["7"].right(0.5))
    s.power(g)
    t = s.put("Q10", r.end.down(1), "down", pin="S", kind="pmos")
    s.wire(r.end, t["S"])
    s.wire(u["6"], u["6"].right(1), u["6"].right(1).to_y(t["G"]), t["G"])
    w = s.wire(t["D"], t["D"].down(2))
    s.name(w.right(1))
    s.put("D10", w, "down")
    l = s.put("L10", s.wire(w, w.right(6)), "right", text="above", pin="1")
    s.power(s.wire(l.end, l.end.right(4)))
    for c, dx in (("C46", 11), ("C47", 18)):
        x = s.wire(g, g.right(dx))
        s.put(c, x, "down")
    s.note("Q10 connects L10 to 24 V until the current reaches the peak that R60 sets. Then it opens for a set time, and D10 carries the coil's current.\n"
           "While the capacitors are empty, R65 and D12 keep that time from getting too long.", title="What happens")
    s.table([("What", "Sum", "Where the numbers come from"),
             ("Peak current", f"0.248 V / 0.13 ohm = {PEAK:.2f} A", "0.248 V: datasheet, with IADJ left open"),
             ("Off time at 23 V", f"{R / 1e3:.1f}k x 490 pF x ln({V:.1f} / {V - 1.24:.1f}) = {OFF:.2f} us", f"{R / 1e3:.1f}k: R64 and R65. 490 pF: C49 + 20 pF in the chip. {V:.1f} V: what they pull to"),
             ("Ripple at 23 V", f"(23 V + 0.5 V) x {OFF:.2f} us / 33 uH = {RIP:.2f} A", "0.5 V: about what D10 drops"),
             ("Average", f"{PEAK:.2f} A - {RIP:.2f} A / 2 = {PEAK - RIP / 2:.2f} A", ""),
             ("Starts, stops", "1.24 V x 110k / 10k = 13.6 V.  13.6 V - 22 uA x 100k = 11.4 V", "1.24 V and 22 uA: datasheet")], title="Sums")

    s = p.section("bank", "2  Flash capacitors", "Hold the energy for a flash.")
    c = s.bank((0, 0), [f"C{n}" for n in range(40, 46)])
    s.power(c[0].start)
    s.put("TP20", c[0].start.right(4), "up")
    s.note(f"6 x 10 mF = 60 mF. At 23 V they hold 60 mF x (23 V)^2 / 2 = 15.9 J. Filling them takes about 60 mF x 23 V / {PEAK - RIP / 2:.2f} A = {0.06 * 23 / (PEAK - RIP / 2):.1f} s.")

    s = p.section("bleed", "4  Discharge", "Empties the capacitors when 24 V goes away or the LED is unplugged.")
    b = s.bank((0, 0), [f"R{n}" for n in range(50, 56)])
    s.power(b[0].start)
    q = s.put("Q11", b[0].end.down(2), "down", pin="D")
    s.wire(b[0].end, q["D"])
    s.name(b[0].end.right(2))
    a = s.wire(q["G"], q["G"].left(4))
    s.put("D11", a, "down", text="left")
    e = s.wire(a, a.left(10))
    s.name(a.left(4))
    r = s.put("R56", e, "up", text="left")
    s.power(r.end)
    k = s.wire(e, e.left(4))
    t = s.put("Q12", s.wire(k, k.down(3)), "down", pin="D")
    h = s.wire(t["G"], t["G"].left(12))
    t = s.put("Q13", s.wire(h, h.down(3)), "down", pin="D")
    s.label(s.wire(h, h.left(4)), "left")
    s.label(s.wire(t["G"], t["G"].left(1)), "left")
    s.note("R56 turns Q11 on by itself, so the capacitors empty unless something stops it. BLEED_HOLD is high while 24 V is there, and Q12 then keeps Q11 off. D11 keeps Q11's gate under about 12 V.\n"
           "R50 to R55 together: 1k / 6 = 167 ohm. From 23 V to 5 V takes 167 ohm x 60 mF x ln(23 / 5) = 15 s. They start at (23 V)^2 / 167 ohm = 3.2 W, 0.5 W each.")

    s = p.section("en", "3  Charger on or off", "High: charging. Two things can pull it low.")
    t = s.put("Q14", (0, 0), "down", pin="D")
    s.label(s.wire(t["G"], t["G"].left(1)), "left")
    r = s.put("R63", t["D"].up(1), "up", text="left")
    s.wire(t["D"], r.start)
    s.power(r.end)
    x = s.wire(r.start, r.start.right(9))
    s.put("TP21", x, "down")
    s.label(s.wire(x, x.right(2)), "right")
    s.note("Q14 stops the charger when the LED is unplugged. U24 on the guards page stops it at 23 V.")

    s = p.section("div", "5  Charge level", "Scaled for U24 on the guards page.")
    r = s.chain((0, 0), ["R66", "R67"], gap=3)
    s.power(r[0].start)
    s.label(s.wire(r[1].start, r[1].start.right(3)), "right")
    s.note("23 V x 10k / 110k = 2.09 V")
    p.rows(["chg", ("bank", "en")], ["bleed", "div"])
