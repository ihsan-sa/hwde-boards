"""How the microcontroller schematic is drawn: schem_draw.py runs draw(p). The nets come from the sheet itself."""


def draw(p):
    p.title("Block basics: smallest useful microcontroller",
            "PCB-0011-A.  An STM32F030 with only the parts it needs to run and be programmed.")

    s = p.section("in", "1  Power in", "3.3 V from a bench supply or another board.")
    j = s.ic("J1", (0, 0), right="1 - 2", w=4)
    c = s.bank(j["1"].right(4), ["C2", "C1", "C4", "C3"])
    s.power(s.wire(j["1"], c[0].start))
    s.note("C1 and C2 sit at the main supply pin, VDD.\nC3 and C4 sit at the analog supply pin, VDDA.\n"
           "ST's datasheet asks for all four.\n\nNothing here protects against a reversed supply.")

    s = p.section("mcu", "4  Microcontroller", "Runs from its own 8 MHz clock, so there is no crystal.")
    u = s.ic("U1", (0, 0), left="NRST - BOOT0 - - - PF0-OSC_IN(PF0) PF1-OSC_OUT(PF1)",
             right="PA0 PA1 PA2 PA3 - PA13(SWDIO) PA14(SWCLK) - PA4 PA5 PA6 PA7 PA9 PA10 PB1",
             top="VDD VDDA", bottom="VSS", w=12)
    s.power(s.wire(u["VDDA"], u["VDDA"].up(1), u["VDD"].up(1)))
    s.wire(u["VDD"], u["VDD"].up(1))
    n = s.wire(u["NRST"], u["NRST"].left(11))
    s.put("C5", n, "down", text="left")
    s.label(n, "left")
    s.put("R1", s.wire(u["BOOT0"], u["BOOT0"].left(4)), "down")
    s.note("R1 holds BOOT0 low, so the chip starts the program in its flash.\nBOOT0 has no pull resistor of its own.", "Start-up")
    s.note("The chip pulls NRST high through about 40k.\nC5 stops noise on the debug wire from resetting it.\n"
           "40k x 100 nF = 4 ms", "Reset")

    s = p.section("swd", "2  Debug header", "Loads and debugs the program.")
    s.ic("J2", (0, 0), right="1 - 2 - 3 - 4 5", w=4)
    s.table([("Pin", "Name", "Use"), ("1", "GND", "Ground"), ("2", "SWCLK", "Debug clock"),
             ("3", "3V3", "Tells the probe the voltage"), ("4", "SWDIO", "Debug data"), ("5", "NRST", "Low resets the chip")])

    s = p.section("io", "3  Signal header", "Four pins for your own use.")
    s.ic("J3", (0, 0), right="1 2 3 4 5", w=4)
    s.table([("Pin", "Name", "Chip pin"), ("1", "IO1", "PA0"), ("2", "IO2", "PA1"), ("3", "IO3", "PA2"),
             ("4", "IO4", "PA3"), ("5", "GND", "Ground")])

    a = p.about("How it works")
    a.flow([("Supply", "3.3 V"), ("U1", "STM32F030"), ("J3", "4 signals")])
    p.rows([("in", ["swd", "io"]), "mcu"])
