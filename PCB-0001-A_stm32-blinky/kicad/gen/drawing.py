"""How the STM32 blinky schematic is drawn: schem_draw.py runs draw(p). The nets come from the sheet itself."""


def draw(p):
    p.title("STM32 blinky board",
            "PCB-0001-A.  The smallest useful STM32 board: 5 V in, one light, and a header to program it.")

    s = p.section("input", "1  5 V in", "From an outside 5 V supply, on a two-pin header.")
    j = s.ic("J1", (0, 0), right="1 - 2", w=4)
    d = s.put("D1", s.wire(j["1"], j["1"].right(4)), "right")
    s.name(j["1"].right(1))
    s.power(s.wire(d.end, d.end.right(2)))
    s.note("Pin 1 is plus. The plug fits both ways round,\nso D1 blocks the current if it goes in backwards.\n"
           "It costs about 0.3 V: +5V is really 4.7 V.")

    s = p.section("supply", "2  3.3 V supply", "A linear regulator turns the 5 V into 3.3 V for everything else.")
    u = s.ic("U2", (0, 0), left="VIN", right="2 4", bottom="GND", w=8)
    c = s.put("C6", s.wire(u["VIN"], u["VIN"].left(4)), "down", text="left")
    s.power(c.start)
    o = u["2"].right(6)
    s.wire(u["4"], u["4"].right(1), u["2"].right(1))
    s.power(s.wire(u["2"], o))
    s.put("C5", o, "down")
    s.note("4.7 V reaches U2. It needs 1.3 V more than it\nputs out at most: 3.3 + 1.3 = 4.6 V.", "Is 5 V enough?", side="right")
    s.note("(4.7 - 3.3) V x 55 mA = 77 mW", "Heat in U2", side="right")
    s.note("C5 must be tantalum. U2 can oscillate\nwith a ceramic capacitor here.", "Don't swap C5", side="right")

    s = p.section("mcu", "4  STM32", "Pins with a cross are free.")
    s.ic("U1", (0, 0), left="VDD_1 VDD_2 VDD_3 VBAT - - VDDA - NRST BOOT0 - 5 6 - 2 - 34 37 - 3 4 - 18 19 20 39 40 41 42 43",
         right="VSS_1 VSS_2 VSS_3 - - VSSA - 10 11 12 13 14 15 16 17 29 30 31 32 33 38 - 45 46 21 22 25 26 27 28", w=18)

    s = p.section("power", "5  STM32 supply capacitors", "Each VDD pin of U1 has its own, close to the pin.")
    c = s.bank((0, 0), ["C2", "C3", "C1", "C11"])
    s.power(c[0].start)
    c = s.bank((0, 7), ["C4", "C10"])
    s.power(c[0].start)
    s.text((17, 8), "C4 and C10 sit at VDDA,\nthe supply of the analog part.\nC11 is the larger store, at VDD_3.")

    s = p.section("clock", "6  8 MHz crystal", "The clock the chip runs from.")
    y = s.put("Y1", (5, 0), "right")
    a = s.put("C7", s.wire(y.start, y.start.left(2)), "down", text="left")
    b = s.put("C8", s.wire(y.end, y.end.right(2)), "down")
    s.label(a.start, "left")
    s.label(b.start, "right")
    s.note("Load on the crystal = 22 / 2 + about 5 pF of board = 16 pF.\n"
           "It is rated for 20 pF, so it runs a few parts in 100 000 fast.\nThat doesn't matter for a blinking light.")

    s = p.section("start", "7  Reset and boot", "Both pins sit at a safe level on their own.")
    c = s.put("C9", (0, 0), "down")
    s.label(c.start, "right")
    r = s.put("R2", (12, 0), "down")
    s.label(r.start, "right")
    s.note("C9 keeps noise off the reset pin.\nR2 holds BOOT0 low, so the chip always\nstarts the program in its flash.")

    s = p.section("light", "3  Light", "On when pin PC13 is low.")
    c = s.chain((0, 0), ["R1", "D2"], gap=2)
    s.label(s.wire(c[1].end, c[1].end.down(1)), "right")
    s.note("The LED takes about 2 V.\n(3.3 - 2) V / 1 k = 1.3 mA\nPC13 may sink 3 mA at most.", side="right")

    s = p.section("debug", "8  Programming header", "For an ST-Link programmer.")
    s.ic("J2", (0, 0), right="1 2 - 3 - 4", w=4)
    s.table([("Pin", "Name", "Use"), ("1", "SWDIO", "Data"), ("2", "SWCLK", "Clock"),
             ("3", "3V3", "Tells the programmer the voltage"), ("4", "GND", "Ground")], side="right")
    s.note("There is no reset pin here. If the programmer can't connect,\nswitch the board's power off and on.")

    a = p.about("How it works")
    a.flow([("5 V in", "J1"), ("Diode D1", "4.7 V"), ("Regulator U2", "3.3 V"), ("STM32 U1", "8 MHz crystal"),
            ("Light D2", "pin PC13")])

    p.rows(["input", "supply", "light"], ["mcu", ("power", ["clock", "start"]), "debug"])
