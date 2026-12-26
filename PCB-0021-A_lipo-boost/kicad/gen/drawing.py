"""How the LiPo boost schematic is drawn: schem_draw.py runs draw(p). The nets come from the sheet itself."""


def draw(p):
    p.title("LiPo charger and 5 V boost",
            "PCB-0021-A.  Runs a 5 V, 1 A USB gadget from one LiPo cell, and charges the cell from USB.")

    s = p.section("usb", "1  USB power in", "5 V from a USB charger. Power only, no data.")
    j = s.ic("J1", (0, 0), right="1 - 2 3 4 - 5 6 7 8 9", w=4)
    c = s.bank(j["1"].right(3), ["C1", "C4"])
    s.power(s.wire(j["1"], c[0].start))

    s = p.section("charger", "2  Battery charger", "Charges the cell and runs the board from USB at the same time.")
    u = s.ic("U1", (0, 0), left="IN - EN2 EN1 CE - ILIM ISET TS TMR", right="OUT - BAT - CHG PGOOD - ITERM",
             bottom="VSS EP", w=9)
    s.power(s.wire(u["IN"], u["IN"].left(2)))
    s.power(s.wire(u["EN2"], u["EN2"].left(2)), "left")
    for k, (pin, ref) in enumerate((("TMR", "R4"), ("TS", "R1"), ("ISET", "R3"), ("ILIM", "R2"))):
        s.put(ref, s.wire(u[pin], (-4 - 4.5 * k, u["TMR"].y + 2)), "down")
    out = u["10"].right(7)
    s.wire(u["11"], u["11"].right(1), u["10"].right(1))
    s.power(s.wire(u["10"], out))
    s.put("C2", out, "down")
    s.note("Charge current\n= 890 / R3 = 890 / 1000 = 0.89 A\n"
           "USB input limit\n= 1610 / R2 = 1610 / 1200 = 1.34 A\n"
           "Longest charge: 10 x 48 s x R4 in k\n= 24480 s = 6.8 hours", "How the resistors were chosen", side="right")
    s.note("R1 stands in for a battery temperature\nsensor. This board has none.\n"
           "EN2 high and EN1 low let R2 set the\ninput limit. CE low keeps charging on.", "Fixed settings", side="right")

    s = p.section("battery", "3  Battery", "One LiPo cell that has its own protection board.")
    j = s.ic("J2", (0, 0), right="1 2 - 3 4", w=4)
    v = s.wire(j["1"], j["1"].right(7))
    s.power(v)
    s.put("C3", v, "down")
    s.note("Pin 1 is the plus side. Check your cell's plug first:\nsome makers wire it the other way round.",
           "Before you plug in a cell")

    s = p.section("boost", "4  5 V boost", "Lifts the battery (3.0 to 4.2 V) or the USB supply to a steady 5 V, up to 1 A.")
    u = s.ic("U2", (0, 0), left="VIN - - EN", right="VOUT - - FB", top="SW", bottom="GND", w=7)
    vin = u["VIN"]
    c = s.bank(vin.left(21), ["C10", "C14"])
    s.power(c[0].start)
    s.wire(c[1].start, vin)
    r = s.put("R9", vin.left(4), "down")
    s.wire(r.end, u["EN"])
    top = u["SW"].up(2)
    coil = s.put("L1", (vin.x - 1, top.y), "right", pin="+SYS")
    s.wire(vin.left(1), coil.start)
    s.wire(coil.end, top, u["SW"])
    vo = u["VOUT"]
    r = s.chain(vo.right(4), ["R10", "R11"])
    s.wire(u["FB"], r[0].end)
    c = s.bank(vo.right(9), ["C11", "C12", "C13"])
    s.wire(vo, c[0].start)
    s.power(c[2].start)
    s.note("0.595 V x (1 + R10 / R11)\n= 0.595 x (1 + 732k / 100k) = 4.95 V\n\n"
           "R9 holds EN high, so the 5 V is on\nunless something pulls EN to ground.",
           "Output voltage", side="right")
    vs = [3.0 + 0.1 * i for i in range(13)]
    s.plot([(vs, [4.95 / (0.9 * v) for v in vs], "")], x="Cell voltage, V", y="Cell current, A",
           title="What 1 A at 5 V takes from the cell", points=[(3.2, 4.95 / (0.9 * 3.2), "1.7 A when nearly empty")],
           size=(16, 6), side="right", ylim=(1.0, 2.0))
    s.note("Worked out for 90 % efficiency (assumed).", side="right")

    s = p.section("usbout", "5  USB-A out", "The 5 V socket for the gadget.")
    j = s.ic("J4", (8, 0), left="1 - 2 - - 3 - 4 5 6", w=4)
    s.power(s.wire(j["1"], j["1"].left(3)))
    r = s.put("R12", j["2"].left(5), "down", text="left")
    s.wire(j["2"], r.start)
    s.wire(j["3"], r.end)
    s.note("R12 ties the two data pins together.\nMost phones then see a plain charger.")

    s = p.section("lights", "6  Charge lights", "Orange while charging, green when full.")
    a = s.chain((6, 0), ["R5", "D1"], gap=1)
    b = s.chain((15.5, 0), ["R6", "D2"], gap=1)
    q = s.put("Q1", s.wire(b[1].end, b[1].end.down(1)), "down")
    r = s.put("R8", (0, 0), "down", pin="+SYS")
    s.power(r.start)
    s.wire(r.start, a[0].start, b[0].start)
    chg = s.wire(r.end, (0, q["G"].y), q["G"])
    s.wire(a[1].end, a[1].end.to_y(chg.y))
    s.label(chg.to_x(0), "left")
    s.note("U1 pulls CHG low while it charges: D1 is on, Q1 is off.\n"
           "When the cell is full CHG goes high and Q1 turns D2 on,\nbut only while PGOOD is low (USB is plugged in).")

    s = p.section("lowbat", "7  Low battery light", "Red when the cell drops under 3.3 V.")
    u = s.ic("U3", (0, 8), left="VIN", right="VOUT", bottom="VSS", w=7, h=3)
    s.power(s.wire(u["VIN"], u["VIN"].left(1)))
    c = s.chain((12, 0), ["R7", "D3"], gap=1)
    s.power(c[0].start)
    n = s.wire(u["VOUT"], c[1].end.to_y(u["VOUT"].y))
    s.wire(c[1].end, n)
    s.label(n, "right")
    s.note("U3 pulls LBO low under 3.3 V (2 % part)\nand lets go again 5 % higher, near 3.5 V.")

    s = p.section("header", "8  Breakout header", "Every useful signal on one 2.54 mm row.")
    s.ic("J3", (0, 0), right="1 2 3 4 - 5 6 - 7", w=4)
    s.table([("Pin", "Name", "Use"), ("1", "GND", "Ground"), ("2", "VBAT", "Straight from the cell"),
             ("3", "+SYS", "USB or cell, 3.0 to 4.4 V"), ("4", "+5V", "Boost output"),
             ("5", "LBO", "Low when the cell is low"), ("6", "EN", "Pull to ground: 5 V off"),
             ("7", "GND", "Ground")], side="right")

    a = p.about("How it works")
    a.flow([("USB in", "5 V"), ("Charger U1", "0.89 A to the cell"), ("Battery", "3.0 to 4.2 V"),
            ("Boost U2", "4.95 V"), ("USB-A out", "up to 1 A")])
    a.note("+SYS is the shared supply: 4.4 V with USB plugged in, else the cell's voltage.\n"
           "With USB plugged in and the gadget at full load, the charger slows down so the USB limit holds.")

    p.rows(["usb", "charger", "battery"], ["boost", "usbout"], ["lights", "lowbat", "header"])
