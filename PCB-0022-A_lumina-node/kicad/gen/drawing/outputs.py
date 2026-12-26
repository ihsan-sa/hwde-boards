"""Light outputs page of the Wi-Fi light controller, drawn by schem_draw.py."""


def draw(p):
    p.title("Light outputs", "Each row reads left to right: the driver chip, then its two outputs. All outputs together may take 12 A.")

    def driver(key, title, ref, a, b, ra, rb, caps, note):
        s = p.section(key, title, "Turns 3.3 V signals into 5.3 V gate pulses.")
        u = s.ic(ref, (0, 0), left="2 - - 4", right="7 - - 5", top="1 8 6", bottom="3", w=10)
        for pin, r, far in (("2", ra, 13), ("4", rb, 5)):
            m = u[pin].left(far)
            s.put(r, s.wire(u[pin], m), "down", text="left")
            s.label(m, "left")
        s.power(s.bank((20, 0), caps)[0].start)
        s.note(note)

    def channel(key, title, says, g, down, q, d, j, note):
        s = p.section(key, title, says)
        t = s.put(q, (0, 0), "down", pin="5")
        n = t["5"].up(1)
        s.wire(t["5"], n)
        m = t["4"].left(4)
        s.wire(t["4"], m)
        s.put(down, m, "down", text="left")
        r = s.put(g, m.left(4), "left", text="above", pin="2")
        s.wire(m, r.start)
        s.label(r.end, "left")
        c = s.put(d, n, "up")
        s.wire(n, n.right(12))
        x = s.ic(j, n.right(12), pin="2", left="1 - - 2", w=8)
        s.wire(c.end, c.end.right(0).to_x(x["1"]), x["1"])
        s.power(c.end)
        s.name(n.right(3))
        s.note(note)

    def pixel(key, title, clamp, r, f, jp, j, note):
        s = p.section(key, title, "Supply, data and ground for one strip.")
        x = s.ic(j, (0, 0), left="1 - - - - 2 - 3", w=8)
        b = s.put(jp, x["1"].left(6), "left", pin="2", text="below")
        s.wire(x["1"], b.start)
        a = s.put(f, b.end.left(6), "left", pin="2", text="above")
        s.wire(b.end, a.start)
        s.power(s.wire(a.end, a.end.left(3)))
        q = s.put(r, x["2"].left(6), "left", pin="2", text="above")
        s.wire(x["2"], q.start)
        m = q.end.left(9)
        s.wire(q.end, m)
        s.put(clamp, m, "down")
        s.label(m, "left")
        s.note(note)

    driver("d12", "1  Driver for channels 1 and 2", "U7", 1, 2, "R30", "R31", ["C32", "C30"],
           "R30 and R31 keep the lights off while the module starts.")
    channel("c1", "2  Channel 1", "Switches the strip's minus wire.", "R40", "R44", "Q4", "D30", "J3",
            "R40 sets the switching time, about 50 ns. R44 keeps Q4 off\nwhen U7 has no power.")
    channel("c2", "3  Channel 2", "The same as channel 1.", "R41", "R45", "Q5", "D31", "J4",
            "D31 passes the kick of a long cable back to VIN\nwhen Q5 turns off.")
    driver("d34", "4  Driver for channels 3 and 4", "U9", 3, 4, "R32", "R33", ["C33", "C34"],
           "The same as driver U7.")
    channel("c3", "5  Channel 3", "The same as channel 1.", "R42", "R46", "Q6", "D32", "J5",
            "5 A at most on each channel.")
    channel("c4", "6  Channel 4", "The same as channel 1.", "R43", "R47", "Q7", "D33", "J6",
            "5 A at most on each channel.")

    s = p.section("buf", "7  Pixel data buffer", "Lifts the data from 3.3 V to the 5 V that pixels want.")
    u = s.ic("U8", (0, 0), left="2 - - 5 - 1 4 9 12 - 10 13", right="3 - - 6 - 8 11", top="14", bottom="7", w=12)
    for pin, r, far in (("2", "R34", 18), ("5", "R35", 9)):
        m = u[pin].left(far)
        s.put(r, s.wire(u[pin], m), "down", text="left")
        s.label(m, "left")
    s.power(s.put("C31", (22, 0), "down").start)
    s.note("Two of the four gates aren't used. Their inputs are\ntied low and their outputs are switched off.")
    pixel("p1", "8  Pixel output 1", "D34", "R48", "F2", "JP1", "J7",
          "The strip gets VIN, 12 to 24 V. For a 5 V strip, cut JP1\nand give the strip its own 5 V supply.\n"
          "If 24 V touches the data wire, R48 burns and D34\nprotects U8.")
    pixel("p2", "9  Pixel output 2", "D35", "R49", "F3", "JP2", "J8",
          "The same as pixel output 1. F2 and F3 are 7 A and\nsoldered in. Keep each strip under 5 A.")
    p.rows(["d12", "c1", "c2"], ["d34", "c3", "c4"], ["buf", "p1", "p2"])
