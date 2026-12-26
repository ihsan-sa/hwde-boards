"""How the PD trigger lite schematic is drawn: schem_draw.py runs draw(p). The nets come from the sheet itself."""


def draw(p):
    p.title("USB-C power trigger, lite",
            "PCB-0016-A.  Asks a USB-C charger for one voltage, set with solder: 9, 12, 15 or 20 V, up to 3 A.")

    s = p.section("input", "1  USB-C in", "The charger's voltage arrives on VBUS.")
    j = s.ic("J1", (0, 0), right="A9 B9 - CC1 CC2 - A12 B12 1 2 3 4", w=6)
    s.note("This socket has no data pins.\nPins 1 to 4 are its metal shell.")

    s = p.section("pd", "2  Asking the charger", "U1 talks to the charger over CC1 and CC2, and asks for the voltage set in box 3.")
    u = s.ic("U1", (0, 0), left="VHV - VBUS", right="CC1 CC2 - CFG1 - 2 3 - DP DM - PG", bottom="GND", w=10)
    v = u["VHV"]
    s.wire(u["VBUS"], u["VBUS"].left(1), v.left(1))
    c = v.left(5)
    r = s.put("R7", s.wire(v, v.left(11)), "left")
    s.name(v.left(10))
    s.put("C1", c, "down", text="left")
    s.power(s.wire(r.end, r.end.left(2)))
    s.note("U1 runs straight from the bus: its supply pin\ntakes up to 32 V and needs only 1 uF.\n\n"
           "R7 is a 0 ohm link. It keeps U1's supply pin\noff the 3 A copper, so its trace can be thin.\nWithout R7 the output stays at 5 V.\n\n"
           "Pins with a cross may stay open.", side="right")

    s = p.section("volts", "3  Voltage choice", "One resistor from CFG1 to ground tells U1 the voltage. Close exactly one link.")
    tops = []
    for i, (r, link) in enumerate((("R1", "JP1"), ("R2", "R5"), ("R3", "JP2"), ("R4", "JP3"))):
        c = s.chain((9 * i, 0), [r, link], gap=2)
        s.name(c[0].end.down(1.5))
        tops.append(c[0].start)
    s.wire(*tops)
    s.label(tops[0], "left")
    s.table([("Output", "Resistor", "Link"), ("9 V", "R1  6.8k", "JP1"), ("12 V", "R2  24k", "R5, fitted at the factory"),
             ("15 V", "R3  56k", "JP2"), ("20 V", "R4  120k", "JP3")])
    s.note("The board comes set to 12 V. To change it, take R5 off first,\nthen bridge one of JP1, JP2 or JP3 with solder.\nA red cross marks a link that is left open.", "Changing the voltage")

    s = p.section("output", "4  Output", "What the charger sends comes out here. There is no regulator.")
    s.ic("J2", (0, 0), left="1 - 2", w=5)
    s.note("3 A at most.\nTwo bare holes, 2.54 mm apart,\nfor wires or a pin header.", side="right")

    s = p.section("light", "5  Power light", "Brighter at a higher voltage.")
    c = s.chain((0, 0), ["R6", "D1"], gap=2)
    s.label(c[0].start, "right")
    s.name(c[0].end.down(1.5))
    s.table([("Output", "LED current"), ("5 V", "(5 - 2) V / 10 k = 0.3 mA"), ("12 V", "(12 - 2) V / 10 k = 1.0 mA"),
             ("20 V", "(20 - 2) V / 10 k = 1.8 mA")], side="right")

    a = p.about("How it works")
    a.flow([("USB-C charger", "J1"), ("One link", "sets the voltage"), ("PD chip U1", "asks for it"), ("Output", "J2, up to 3 A")])

    p.rows(["input", "pd"], ["volts", ("output", "light")])
