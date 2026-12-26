"""How the connector sheet is drawn: schem_draw.py runs draw(p). The nets come from the sheet itself."""


def draw(p):
    p.title("Connectors", "One plug for commands and one for the motor's sensors. Every signal is guarded against static.")

    s = p.section("ctl", "1  Command plug", "Serial link to whatever controls the drive.")
    j = s.ic("J701", (0, 0), right="2 - - - - - 3 - - - - - 4 - 1", bottom="5 6", w=7)
    f = s.put("F701", j["2"].right(11), "right")
    s.wire(j["2"], f.start)
    s.name(j["2"].right(2))
    s.power(s.wire(f.end, f.end.right(3)))
    s.power(s.wire(j["1"], j["1"].right(3)))
    s.nc(j["5"])
    s.nc(j["6"])
    for n, d, r in (("3", "D701", "R701"), ("4", "D702", "R702")):
        d = s.put(d, j[n].right(11), "down", pin="1")
        r = s.put(r, j[n].right(15), "right")
        s.wire(j[n], d.start, r.start)
        s.name(j[n].right(2))
        s.label(s.wire(r.end, r.end.right(1)))
    s.table([("Pin", "Signal"), ("1", "Ground"), ("2", "5 V out, 0.2 A"), ("3", "Data out of this board"), ("4", "Data into this board")], side="right")

    s = p.section("sen", "2  Motor sensor plug", "Hall sensors, an encoder, or both.")
    j = s.ic("J702", (0, 0), right="1 - 3 4 5 - 6 7 8 - 2", bottom="9 10", w=7)
    f = s.put("F702", j["1"].right(11), "right")
    s.wire(j["1"], f.start)
    s.name(j["1"].right(2))
    s.power(s.wire(f.end, f.end.right(3)))
    for n in "345678":
        s.label(s.wire(j[n], j[n].right(2)))
    s.power(s.wire(j["2"], j["2"].right(3)))
    s.nc(j["9"])
    s.nc(j["10"])
    s.table([("Pin", "Signal"), ("1", "5 V out, 0.2 A"), ("2", "Ground"), ("3, 4, 5", "Hall sensors A, B, C"), ("6, 7, 8", "Encoder A, B, Z")], side="right")
    s.note("F701 and F702 cut the current if a\ncable shorts, and recover on their own.", side="right")

    s = p.section("hall", "3  Hall sensor inputs", "Hall sensors only pull low. The 4.7k resistors pull the line back up to 3.3 V.")
    for i, x in enumerate("ABC"):
        r = s.put(f"R70{i + 3}", (i * 34 + 8, 0), "right")
        d = s.put(f"D70{i + 3}", r.start.left(3), "down", pin="1")
        s.wire(r.start, d.start, d.start.left(3))
        s.label(d.start.left(3), "left")
        m = r.end.right(2)
        u = s.put(f"R70{i + 6}", m, "up", pin="1")
        s.power(u.end)
        c = s.put(f"C70{i + 1}", m.right(4), "down")
        s.wire(r.end, m, c.start, c.start.right(2))
        s.label(c.start.right(2))

    s = p.section("enc", "5  Encoder inputs", "For encoders that drive the line both ways, so there are no pull-ups.")
    for i, x in enumerate("ABZ"):
        r = s.put(f"R7{i + 9:02d}", (i * 34 + 8, 0), "right")
        d = s.put(f"D7{i + 9:02d}", r.start.left(3), "down", pin="1")
        s.wire(r.start, d.start, d.start.left(3))
        s.label(d.start.left(3), "left")
        c = s.put(f"C70{i + 4}", r.end.right(6), "down")
        s.wire(r.end, c.start, c.start.right(2))
        s.label(c.start.right(2))

    s = p.section("filt", "4  How fast the inputs are", "Each filter takes out short spikes.")
    s.table([("Input", "Filter", "Time"), ("Hall, falling", "100 ohm x 2.2 nF", "0.2 us"),
             ("Hall, rising", "4.7k x 2.2 nF", "10 us"),
             ("Encoder, both ways", "100 ohm x 2.2 nF", "0.2 us")])
    p.rows(["ctl", "sen"], ["hall", "filt"], ["enc"])
