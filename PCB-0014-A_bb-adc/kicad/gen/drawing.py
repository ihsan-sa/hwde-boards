"""How the 16-bit converter schematic is drawn: schem_draw.py runs draw(p). The nets come from the sheet itself."""


def draw(p):
    p.title("Block basics: 16-bit voltage measurement",
            "PCB-0014-A.  Measures 0 to 5 V and sends the number to a microcontroller over SPI.")

    s = p.section("in", "1  Input divider", "Brings 5 V down to 2 V, the range the converter can read.")
    j = s.ic("J1", (0, 0), right="1 - 2", w=4)
    d = s.chain(j["1"].right(10), ["R1", "R2", "R3"], "right", gap=10)
    s.wire(j["1"], d[0].start)
    t = s.wire(d[2].end, d[2].end.right(5))
    s.label(t.right(0), "right")
    e = s.chain(t, ["R4", "R5", "R8"], "down", gap=2)
    s.note("Five equal resistors: 2 / 5 = 0.4\n5 V x 0.4 = 2.0 V\n\n"
           "The input is a 1 Mohm load. A source of 200 ohm\nmakes the reading 1 mV low at 5 V.\n\n"
           "AGND_SENSE is the ground end of the divider.\nThe converter measures from there, and R8 joins\nit to ground at one point.", at=(0, 6))

    s = p.section("buf", "2  Buffer and filter", "U3 copies the divider's voltage and can drive the converter.")
    u = s.ic("U3", (0, 0), left="3 - 4", right="1", top="5", bottom="2", w=8)
    o = s.wire(u["1"], u["1"].right(3))
    s.wire(u["4"], u["4"].left(1), u["4"].left(1).down(8), o.to_y(u["4"].down(8)), o)
    c = s.bank((-15, 0), ["C6"])
    r = s.put("R6", o.right(5), "right")
    s.wire(o, r.start)
    n = s.wire(r.end, r.end.right(4))
    s.put("C7", n, "down")
    s.label(s.wire(n, n.right(2)), "right")
    s.note("The divider alone looks like 240k, too weak for\nthe short current pulses the converter takes.\n"
           "C7 supplies those pulses. R6 keeps U3 steady with C7 on it.\n49.9 ohm x 1 nF = 50 ns")

    s = p.section("ref", "3  Reference", "A very steady 2.048 V. Every reading is compared with it.")
    u = s.ic("U2", (0, 0), left="VIN - - 1 3", right="VOUT - - 5 7 8", bottom="GND", w=9)
    c = s.put("C4", u["VIN"].left(4), "down", text="left")
    s.wire(u["VIN"], c.start)
    s.power(c.start)
    c = s.bank(u["VOUT"].right(4), ["C3", "C5"])
    s.wire(u["VOUT"], c[0].start)
    s.label(s.wire(c[1].start, c[1].start.right(9)), "right")
    s.note("Wait at least 50 ms after power-up before you\ntrust a reading. C3 and C5 have to charge first.")

    s = p.section("adc", "4  Converter", "Turns the voltage into a number from 0 to 65535.")
    u = s.ic("U1", (0, 0), left="REF - +IN - -IN", right="CS/SHDN - DCLOCK - DOUT", top="VDD", bottom="GND", w=11)
    v = s.wire(u["VDD"], u["VDD"].up(3))
    c = s.bank(v.right(9), ["C2", "C8"])
    s.wire(v, c[0].start)
    r = s.put("R7", v.left(5), "left", pin="2")
    s.wire(v, r.start)
    s.power(s.wire(r.end, r.end.left(4)))
    s.note("R7, C2 and C8 keep noise on the 3.3 V supply\nout of the converter.")

    s = p.section("hdr", "5  Power and data", "To the microcontroller. Everything runs from 3.3 V.")
    j = s.ic("J2", (0, 0), right="1 - 2 - - 3 4 5 - 6", w=4)
    c = s.put("C1", j["1"].right(9), "down")
    s.power(s.wire(j["1"], c.start))
    s.table([("Pin", "Name", "Use"), ("1", "+3V3", "Supply in"), ("2", "GND", "Ground"),
             ("3", "CS", "Low starts a reading"), ("4", "SCLK", "Clock in"), ("5", "DOUT", "Data out"), ("6", "GND", "Ground")],
            side="right")

    s = p.section("sums", "6  Reading the number", "")
    s.table([("At J1", "At U1", "Number")] + [(f"{v:.2f} V", f"{v * .4:.3f} V", str(min(65535, round(v / 5.12 * 65536)))) for v in (0, 1, 2.5, 5, 5.12)])
    s.note("Full scale = 2.048 V / 0.4 = 5.12 V\nOne step = 5.12 V / 65536 = 78 uV\nVoltage at J1 = number x 78.125 uV", side="right")

    s = p.section("holes", "7  Mounting holes", "M3 screws. Not connected to anything.")
    for k in range(4):
        s.mark(f"H{k + 1}", (6 * k, 0))

    a = p.about("How it works")
    a.flow([("Input", "0 to 5 V"), ("R1 to R5", "x 0.4"), ("U3", "buffer"), ("U1", "16 bits"), ("J2", "SPI")])
    p.rows(["in", "buf"], ["ref", "adc"], ["hdr", ("sums", "holes")])
