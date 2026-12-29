"""Supply page of the temperature and humidity sensor, drawn by schem_draw.py."""


def draw(p):
    p.anodes(D1="2")
    p.title("3.3 V supply", "Takes 5 V from a USB-C cable, protects it and makes 3.3 V.")

    s = p.section("usb", "1  USB-C socket", "Power only. The data pins stay open.")
    j = s.ic("J1", (0, 0), right="A4B9 - B4A9 - CC1 - CC2 - - DP1 DN1 DP2 DN2 - SBU1 SBU2", bottom="GND EH", w=14)
    v = s.wire(j["A4B9"], j["A4B9"].right(3))
    s.wire(j["B4A9"], j["B4A9"].right(3), v)
    s.power(v)
    a = s.put("R1", j["CC1"].right(11), "down")
    b = s.put("R2", j["CC2"].right(4), "down")
    s.wire(j["CC1"], a.start)
    s.wire(j["CC2"], b.start)
    s.note("R1 and R2 ask the charger for 5 V.\nEach CC pin needs its own resistor.")
    s.pair("D3", (22, 15), ends="1 2", joined="3", kind="tvs")
    s.note("D3 guards both CC pins from static when a cable goes in.")

    s = p.section("prot", "2  Protection", "Between the socket and the regulator.")
    c = s.put("C1", (0, 0), "down")
    s.power(c.start)
    f = s.put("F1", c.start.right(7), "right", pin="1")
    s.wire(c.start, f.start)
    d = s.put("D1", f.end.right(5), "down", pin="1")
    s.wire(f.end, d.start)
    s.power(d.start)
    s.note("F1 opens when too much current flows, and closes again after it cools.\n"
           "D1 cuts off voltage spikes. It sits behind F1, so F1 limits the\ncurrent if an adapter puts out too much voltage.\n\n"
           "USB-C allows at most 10 uF on the cable side at plug-in.\nC1 is the only capacitor before F1. Don't add more there.")

    s = p.section("ldo", "3  3.3 V regulator", "U1 turns the extra 1.7 V into heat.")
    u = s.ic("U1", (0, 0), left="VIN", right="2 4", bottom="GND", w=8)
    c = s.put("C2", u["VIN"].left(11), "down")
    s.wire(c.start, u["VIN"])
    s.power(c.start)
    c = s.put("C3", u["2"].right(5), "down")
    s.wire(u["4"], u["4"].right(1), u["2"].right(1))
    s.wire(u["2"], c.start)
    s.power(c.start)
    s.note("C3 is a tantalum capacitor because U1 needs some resistance\nin it to stay stable. Don't swap it for a ceramic one.")
    s.note("(5.0 V - 3.3 V) x 0.3 A = 0.51 W", "Heat at 0.3 A")

    s = p.section("light", "4  Power light", "On when 3.3 V is there.")
    c = s.chain((0, 0), ["D2", "R3"], gap=1)
    s.power(c[0].start)
    p.rows(["usb", ("prot", ["ldo", "light"])])
