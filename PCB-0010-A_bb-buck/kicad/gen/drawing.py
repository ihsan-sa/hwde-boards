"""How the buck converter schematic is drawn: schem_draw.py runs draw(p). The nets come from the sheet itself."""


def draw(p):
    p.title("Block basics: 24 V to 5 V buck converter",
            "PCB-0010-A.  Takes 18 to 30 V and makes a steady 5 V, up to 2 A.")

    s = p.section("in", "1  Power in", "18 to 30 V from a bench supply.")
    j = s.ic("J1", (0, 0), right="1 - 2", w=4)
    c = s.bank(j["1"].right(3), ["C2", "C3", "C10", "C1"])
    s.power(s.wire(j["1"], c[0].start))
    s.note("U1 draws its current in short pulses.\nThese capacitors supply the pulses.\n"
           "C1 is the small, fast one. It sits right at U1.\n\n"
           "Nothing here protects against a reversed supply.\nCheck plus and minus before you switch on.")

    s = p.section("buck", "2  Buck converter", "U1 switches the input on and off 400,000 times a second. L1 smooths that into 5 V.")
    u = s.ic("U1", (0, 0), left="VIN EN - PG - VCC", right="BOOT - - - SW - - FB", bottom="PGND EP", w=9)
    s.power(s.wire(u["VIN"], u["VIN"].left(2)))
    s.wire(u["EN"], u["EN"].left(1), u["VIN"].left(1))
    s.put("C7", s.wire(u["VCC"], u["VCC"].left(3)), "down", text="left")
    cb = s.put("C6", u["BOOT"].right(3), "down")
    s.wire(u["BOOT"], cb.start)
    sw = s.wire(u["SW"], u["SW"].right(11))
    s.wire(cb.end, cb.end.to_y(sw))
    s.put("TP1", sw, "up")
    coil = s.put("L1", sw.right(3), "right", pin="SW")
    s.wire(sw, coil.start)
    d = s.chain(coil.end.right(2), ["R1", "R2"], gap=1)
    s.wire(coil.end, d[0].start)
    s.power(d[0].start)
    s.wire(u["FB"], d[0].end.to_y(u["FB"]), d[0].end)
    s.put("TP2", u["FB"].right(9).down(4), "up")

    s = p.section("out", "3  5 V out", "Up to 2 A for the load.")
    j = s.ic("J2", (35, 0), left="1 - 2", w=4)
    c = s.bank(j["1"].left(33), ["C4", "C5", "C8", "C9"])
    s.power(c[0].start)
    s.wire(c[3].start, j["1"])
    s.note("Four 22 uF capacitors, because U1's datasheet\nasks for 4 x 22 uF at 400 kHz and 5 V.\nFewer could make the output ring.")

    s = p.section("sums", "4  How the values were chosen", "")
    vs = [18 + 0.5 * i for i in range(25)]
    rip = lambda v: 5 * (1 - 5 / v) / (15e-6 * 400e3)
    s.plot([(vs, [rip(v) for v in vs], "")], x="Input voltage, V", y="Ripple in L1, A peak to peak", size=(15, 7),
           ylim=(0, 1), title="Ripple current with 15 uH", points=[(24, rip(24), "0.66 A at 24 V")])
    s.note("1.00 V x (1 + R1 / R2)\n= 1.00 x (1 + 102k / 25.5k) = 5.00 V", "Output voltage", side="right")
    s.note("5 V x (1 - 5 / 24) / (15 uH x 400 kHz) = 0.66 A\n"
           "Highest current in L1, at 30 V in and 2 A out:\n2 + 0.69 / 2 = 2.35 A", "Coil current", side="right")

    s = p.section("holes", "5  Mounting holes", "M3 screws.")
    for k, h in enumerate(("H1", "H2")):
        s.mark(h, (6 * k, 0))

    a = p.about("How it works")
    a.flow([("Supply", "18 to 30 V"), ("U1 and L1", "step it down"), ("Load", "5 V, 2 A")])
    p.rows(["in", "buck"], ["out", "sums", "holes"])
