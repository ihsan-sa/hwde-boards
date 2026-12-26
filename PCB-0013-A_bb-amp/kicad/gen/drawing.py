"""How the sensor amplifier schematic is drawn: schem_draw.py runs draw(p). The nets come from the sheet itself."""


def draw(p):
    p.title("Block basics: bridge sensor amplifier",
            "PCB-0013-A.  Makes a sensor's few millivolts 139 times bigger, so a converter can read them.")

    s = p.section("in", "1  Power in", "3.3 V from a bench supply or another board.")
    j = s.ic("J3", (0, 0), right="1 - 2", w=4)
    c = s.bank(j["1"].right(4), ["C2", "C1", "C3"])
    s.power(s.wire(j["1"], c[0].start))
    s.note("C1 sits at U1 and C3 sits at U2.\nNothing here protects against a reversed supply.")

    # Section 4 is drawn before 2: KiCad takes U2's Note from the half that is last in the file, and the board has U2A's.
    s = p.section("out", "4  Second amplifier and output", "Amplifies 3.49 times more.")
    u = s.ic("U2", (0, 0), unit=2, left="5 - 6", right="7", w=8)
    fb = s.wire(u["6"], u["6"].left(2), u["6"].left(2).down(5))
    r = s.put("R4", fb.right(8), "right", pin="2")
    s.wire(fb, r.start)
    s.wire(r.end, u["7"].right(4).to_y(r.end), u["7"].right(4))
    s.put("R5", fb, "down")
    j = s.ic("J2", u["7"].right(12), pin="1", left="1 - 2", w=4)
    s.wire(u["7"], j["1"])
    s.note("1 + R4 / R5 = 1 + 24.9k / 10.0k = 3.49", "Gain")

    s = p.section("ref", "2  Zero level", "Lifts the output to 0.25 V when the sensor reads zero.")
    d = [s.put("R2", (0, 0), "down", text="left")]
    d.append(s.put("R3", d[0].end.down(1), "down", text="left"))
    s.wire(d[0].end, d[1].start)
    s.power(d[0].start)
    u = s.ic("U2", d[0].end.right(26), pin="3", unit=1, left="3 - 2", right="1", top="8", bottom="4", w=8)
    c = s.put("C4", d[0].end.right(14), "down")
    s.wire(d[0].end, c.start, u["3"])
    o = s.wire(u["1"], u["1"].right(3))
    s.wire(u["2"], u["2"].left(1), u["2"].left(1).down(6), o.to_y(u["2"].down(6)), o)
    s.label(o, "right")
    s.note("3.3 V x 10.0k / (121k + 10.0k) = 0.252 V\nIt moves with the 3.3 V supply.\n\n"
           "U2 copies this voltage because U1's REF pin\nneeds a source of under 2 ohm. A bare divider\n"
           "would let noise shared by both wires through.")

    s = p.section("amp", "3  First amplifier", "Amplifies the difference between the two sensor wires, 39.9 times.")
    j = s.ic("J1", (0, 0), right="2 - 1 - 3", w=4)
    u = s.ic("U1", j["2"].right(17), pin="4", left="4 - 1 - - 2 - - 3", right="7 - - 6", top="8", bottom="5", w=9)
    s.wire(j["2"], u["4"])
    s.wire(j["1"], u["1"])
    r = s.put("R1", u["2"].left(4), "down", text="left")
    s.wire(u["2"], r.start)
    s.wire(u["3"], r.end)
    s.note("1 + 49.4k / R1 = 1 + 49.4k / 1.27k = 39.9", "Gain")

    s = p.section("sums", "5  What comes out", "")
    f = lambda mv: 0.252 + 139.2 * mv / 1000
    s.plot([([-1, 20], [f(-1), f(20)], "")], x="Sensor voltage, mV", y="Output, V", size=(34, 10), ylim=(0, 3.5),
           title="Output against sensor voltage", points=[(20, f(20), "3.04 V at 20 mV")])
    s.table([("Sensor", "Output")] + [(f"{mv} mV", f"{f(mv):.2f} V") for mv in (-1, 0, 5, 10, 15, 20)], side="right")
    s.note("39.9 x 3.49 = 139.2 in all\nOutput = 0.252 V + 139.2 x sensor voltage", side="right")

    a = p.about("How it works")
    a.flow([("Sensor", "-1 to 20 mV"), ("U1", "x 39.9"), ("U2", "x 3.49"), ("Output", "0.1 to 3.0 V")])
    p.rows(["in", "ref"], ["amp", "out"], ["sums"])
