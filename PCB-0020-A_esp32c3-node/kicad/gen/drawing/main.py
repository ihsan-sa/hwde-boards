"""Radio module and sensor page of the ESP32-C3 sensor node, drawn by schem_draw.py."""


def draw(p):
    p.title("Radio module and sensor", "The ESP32-C3 module, and everything it talks to.")

    s = p.section("mod", "1  ESP32-C3 module", "Wi-Fi and Bluetooth, with its antenna, clock and flash inside. Pins with a cross have nothing behind them.")
    u = s.ic("U1", (0, 0), left="3 - 8 23 22 5 - 27 26 - 4 7 9 10 15 17 24", right="6 - 20 21 - 16 - 12 13 18 19 30 31 - 25 28 29 32 33 34 35",
             bottom="GND", w=24)
    c = s.bank(u["3V3"].left(22), ["C10", "C11"])
    s.wire(c[1].start, u["3V3"])
    s.power(c[0].start)

    s = p.section("reset", "2  Reset", "Hold to stop, let go to start.")
    r = s.put("R10", (0, 0), "down")
    m = s.wire(r.end, r.end.down(1))
    b = s.put("SW1", m, "down", text="left")
    c = s.put("C12", s.wire(m, m.right(5)), "down")
    s.label(s.wire(m.right(5), m.right(8)), "right")
    s.note("10 k x 1 uF = 10 ms: the module\nstarts once 3.3 V is steady.")

    s = p.section("boot", "3  Program mode", "Hold BOOT and tap RESET.")
    r = s.put("R11", (0, 0), "down")
    m = s.wire(r.end, r.end.down(1))
    b = s.put("SW2", m, "down")
    s.label(m, "right")
    s.note("High at start: run the program.\nLow at start: load a new one.")

    s = p.section("strap", "4  Start-up levels", "The module reads these pins as it starts.")
    for ref, x in (("R12", 0), ("R13", 8)):
        r = s.put(ref, (x, 0), "down")
        s.label(s.wire(r.end, r.end.down(1)), "right")
    s.note("Both must be high then. They also go to\npads on J4, so don't pull them low there\nwhile the board starts.")

    s = p.section("light", "5  Light", "On when IO10 is high.")
    c = s.chain((0, 0), ["R16", "D10"], gap=1)
    s.label(c[0].start, "right")
    s.note("1 k keeps it under 1 mA.")

    s = p.section("sensor", "6  Air sensor", "Temperature, humidity and pressure.")
    u = s.ic("U5", (0, 0), left="8 6 2 - 3 4", right="5 - 1 7", w=8)
    c = s.bank(u["VDD"].left(22), ["C13", "C14"])
    s.wire(c[1].start, u["VDD"])
    s.power(c[0].start)
    x = u["VDD"].left(2)
    s.wire(u["VDDIO"], x.to_y(u["VDDIO"]), x)
    s.wire(u["CSB"], x.to_y(u["CSB"]), x.to_y(u["VDDIO"]))
    s.note("CSB high picks I2C. SDO low sets the address to 0x76.\nIt sits away from the regulator and the module: their heat\nwould spoil the reading.")

    s = p.section("qwiic", "7  I2C wires and Qwiic socket", "For more sensors, on the same two wires.")
    j = s.ic("J3", (0, 0), left="2 - 3 4 - 1", right="5 6", w=6)
    a = s.put("R14", (-22, 0), "down")
    b = s.put("R15", (-14, 0), "down")
    s.label(s.wire(a.end, a.end.down(1)), "right")
    s.label(s.wire(b.end, b.end.down(1)), "right")
    s.note("R14 and R15 pull both wires up, for the sensor and the socket.\nKeep what you plug in under about 100 mA.")

    s = p.section("pads", "8  Pads at the board's edge", "A red cross is bare holes, with no part fitted.")
    s.ic("J4", (0, 0), right="1 2 3 4 5 6 7 8", w=5)
    s.ic("J5", (16, 0), right="1 - 2 - 3 - 4", w=5)
    s.note("IO20 and IO21 are the serial port: receive and send.")
    p.rows(["mod", ("reset", "boot"), ("strap", "light")], ["sensor", "qwiic", "pads"])
