"""How the PD trigger schematic is drawn: schem_draw.py runs draw(p). The nets come from the sheet itself."""


def draw(p):
    p.title("USB-C power trigger, 100 W",
            "PCB-0003-B.  Asks a USB-C charger for 5, 9, 12, 15 or 20 V and passes it on, up to 5 A.")

    s = p.section("input", "1  USB-C in", "The charger's voltage arrives on VBUS and goes straight through the board.")
    j = s.ic("J1", (0, 0), left="Dp1 Dp2 Dn1 Dn2 - SBU1 SBU2", right="A4-B9 B4-A9 - CC1 CC2 - A1-B12 B1-A12 1 2 3 4", w=7,
             says={"A6": "D+", "B6": "D+", "A7": "D-", "B7": "D-", "A8": "SBU1", "B8": "SBU2", "A4-B9": "VBUS", "B4-A9": "VBUS",
                   "A5": "CC1", "B5": "CC2", "A1-B12": "GND", "B1-A12": "GND", "1": "shell", "2": "shell", "3": "shell", "4": "shell"})
    v = j["A4-B9"]
    s.wire(j["B4-A9"], j["B4-A9"].right(1), v.right(1))
    c = s.bank(v.right(8), ["C1A", "C1B", "C2"])
    s.wire(v, c[0].start)
    s.power(c[0].start)
    d = s.ic("D1", c[2].start.right(9), left="4 5 6", right="1 2 3 7", w=6, pin="4")
    s.wire(c[2].start, d["4"])
    s.wire(d["4"].left(1), d["5"].left(1), d["6"].left(1))
    s.wire(d["5"], d["5"].left(1))
    s.wire(d["6"], d["6"].left(1))
    e = s.ic("D7", v.right(8).down(7), left="1 2", right="3", w=6, pin="1", says={"1": "CC1", "2": "CC2", "3": "GND"})
    for pin, to, out in (("A5", "1", 3), ("B5", "2", 2)):
        turn = j[pin].right(out)
        s.wire(j[pin], turn, turn.to_y(e[to]), e[to])
        s.name(e[to].left(4))
    s.note("D1 stays out of the way up to 22 V and holds\nspikes to about 28 V.\n"
           "The capacitors are 50 V types: at 20 V a\nlower-rated one loses much of its capacitance.", "Spikes", side="right")
    s.note("D7 stays out of the way up to 5 V and takes static\nshocks on CC1 and CC2 to ground. It can't hold\n"
           "off 20 V if VBUS ever touches a CC pin.", "Static", side="right")
    s.note("The data pins and SBU pins are not used.", "J1", side="right")

    s = p.section("pd", "3  Asking the charger", "U1 talks to the charger over CC1 and CC2, and asks for the voltage set in box 4.")
    u = s.ic("U1", (0, 0), left="VBUS - - - VDD", right="CC1 CC2 - CFG1 CFG2 CFG3 - DP DM - PG", bottom="GND", w=10)
    a = s.put("R1", s.wire(u["VBUS"], u["VBUS"].left(6)), "left")
    s.name(u["VBUS"].left(5.5))
    b = s.chain(s.wire(u["VDD"], u["VDD"].left(6)), ["R2B", "R2A"], "left", gap=3)
    s.name(u["VDD"].left(3.5))
    s.name(b[0].end.left(3))
    s.put("C5", u["VDD"].left(4), "down", text="left")
    n = b[1].end.left(2)
    s.wire(b[1].end, n, n.to_y(a.end), a.end)
    r = s.put("R14", s.wire(n.to_y(a.end), n.to_y(a.end).left(3)), "left")
    s.name(n.to_y(a.end).left(2.5))
    s.power(s.wire(r.end, r.end.left(2)))
    s.wire(u["DP"], u["DP"].right(6), u["DM"].right(6), u["DM"])
    s.name(u["DP"].right(1))
    s.note("U1 holds VDD at 3.3 V by itself and may sink 30 mA.\n"
           "At 20 V: (20 - 3.3) V / 1020 = 16.4 mA\nAt 5 V: (5 - 3.3) V / 1020 = 1.7 mA\n"
           "Heat at 21 V: 0.154 W in each 510R, rated 0.25 W", "R2A and R2B feed U1", side="right")
    s.note("R1 protects pin 8, which takes 13.5 V at most.\n"
           "The two data pins are tied together: only USB PD\nis used, not the older charging methods.\n"
           "CC1 and CC2 need no resistors, U1 has them inside.", "Other pins", side="right")

    s = p.section("switch", "4  Voltage switch", "Three small switches choose the voltage. Set them before you plug in.")
    w = s.ic("SW1", (0, 0), left="1 - - 2 - - 3", right="6 - - 5 - - 4", w=5)
    ends = []
    for pin, ref in (("1", "R3"), ("2", "R4"), ("3", "R5")):
        r = s.put(ref, s.wire(w[pin], w[pin].left(5)), "left")
        s.name(w[pin].left(4.5))
        ends.append(r.end)
    top = ends[0].left(1)
    s.wire(ends[0], top, ends[2].left(1), ends[2])
    s.wire(ends[1], ends[1].left(1))
    s.label(top, "left")
    s.table([("Output", "1", "2", "3"), ("5 V", "OFF", "any", "any"), ("9 V", "ON", "ON", "ON"),
             ("12 V", "ON", "ON", "OFF"), ("15 V", "ON", "OFF", "OFF"), ("20 V", "ON", "OFF", "ON")],
            title="Switch settings", side="right")
    s.note("ON ties the line to ground. OFF lets its 100k\npull it up to VDD. With all three off you get\n5 V, the safe one.",
           side="right")

    s = p.section("output", "2  Outputs", "The same voltage on both.")
    j = s.ic("J2", (0, 0), left="1 - 2", says={"1": "+", "2": "-"})
    k = s.ic("J3", (0, 7), left="1 - 2", says={"1": "+", "2": "-"})
    f = s.put("F1", s.wire(k["1"], k["1"].left(7)), "left")
    s.name(k["1"].left(5.5))
    s.power(s.wire(f.end, f.end.left(2)))
    s.note("5 A on the screw terminal.\n0.75 A on the small header. F1 holds 1 A in a\ncool room, less in a warm one, and trips by\n1.8 A. It resets when it cools.\n\n"
           "There is no switch and no regulator here.\nWhat the charger sends comes out.", side="right")

    s = p.section("check", "5  Is it above 5 V?", "Q1 is two transistors in one package. They drive the red and green lights.")
    z = s.put("D2", (0, 0), "down", pin="K", text="left")
    s.label(s.wire(z.start, z.start.up(2)), "right")
    r = s.put("R6", s.wire(z.end, z.end.down(2)), "down")
    s.name(z.end.down(1.5))
    lo = s.wire(r.end, r.end.down(1))
    s.put("R7", lo, "down")
    q = s.put("Q1", s.wire(lo, lo.right(6)), pin="2", half="2 6 1")
    s.name(lo.right(1))
    c = s.wire(q["6"], q["6"].up(2))
    r = s.put("R8", c, "up")
    s.label(r.end, "right")
    r = s.put("R9", s.wire(c, c.right(6)), "right")
    s.name(c.right(1.5))
    t = s.put("Q1", s.wire(r.end, r.end.right(5)), pin="5", half="5 3 4")
    s.name(r.end.right(0.5))
    s.label(s.wire(t["3"], t["3"].up(3)), "right")
    s.note("The first half of Q1 turns on at about 0.6 V.\nR7 then takes 0.6 V / 4.7k = 0.13 mA, all through R6.\n"
           "R6 drops 0.13 mA x 6.8k = 0.87 V.\n6.2 V (D2) + 0.87 V (R6) + 0.6 V (Q1) = 7.7 V\n"
           "D2 may be 5.8 to 6.6 V: 7.2 to 8.3 V with that and\nthe transistor's spread. A 5 V charger gives 5.25 V\nat most, a 9 V one 8.55 V at least.",
           "Where it flips", side="right")
    s.note("Above about 7.7 V the first half pulls HV_OK low (green on).\nBelow it, HV_OK is high and the second half\n"
           "pulls FB_K low (red on).", "What it drives", side="right")

    s = p.section("lights", "6  Lights", "Exactly one of red and green is on while the board has power.")
    for x, refs in ((0, ["R10", "D3"]), (9, ["R12", "D5"]), (21, ["R13", "D6"])):
        c = s.chain((x, 0), refs, gap=2)
        s.label(c[0].start, "right")
        if refs[1] != "D3":
            s.label(c[1].end, "right")
    s.table([("Light", "On when"), ("D3", "The board has power"), ("D5 red", "Output is 5 V: chosen, or the charger refused"),
             ("D6 green", "The charger gave more than 5 V")], side="right")
    s.note("D3 takes (5 - 2.2) V / 3.3k = 0.85 mA at 5 V\nand (20 - 2.2) V / 3.3k = 5.4 mA at 20 V.", side="right")

    a = p.about("How it works")
    a.flow([("USB-C charger", "J1"), ("Switch SW1", "sets the voltage"), ("PD chip U1", "asks for it"),
            ("Check Q1", "above 5 V?"), ("Outputs", "J2 5 A, J3 0.75 A")])

    p.rows(["input", "output"], ["pd", "switch"], ["check", "lights"])
