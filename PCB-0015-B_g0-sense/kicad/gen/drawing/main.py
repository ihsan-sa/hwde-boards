"""Sensor and microcontroller page, drawn by schem_draw.py."""


def draw(p):
    p.title("Sensor and microcontroller", "The STM32 reads the sensor over two wires and sends the result out of J4.")

    s = p.section("mcu", "1  Microcontroller", "Runs from its own clock. Pins with a cross are free.")
    u = s.ic("U2", (0, 0), left="NRST - - - - - 18 19 - 9 10 - 17 16 - 12", right="1 2 3 7 8 11 13 14 15 20", top="4", bottom="5", w=20)
    v = s.wire(u["4"], u["4"].up(4))
    c = s.bank(v.right(4), ["C10", "C11"])
    s.wire(v, c[0].start)
    s.power(v)

    s = p.section("sens", "2  Sensor", "SHT40. Measures temperature and humidity. Its address is 0x44.")
    u = s.ic("U3", (0, 0), left="SDA - SCL", right="VDD - VSS", w=9)
    c = s.put("C13", u["VDD"].right(4), "down")
    s.power(s.wire(u["VDD"], c.start))

    s = p.section("pull", "3  Pull-ups", "Hold both sensor wires high.")
    r = s.bank((0, 0), ["R10"])
    q = s.put("R11", (9, 0), "down", pin="2")
    s.label(s.wire(q.end, q.end.down(1)), "right")

    s = p.section("qw", "5  Qwiic connector", "For more sensor boards, up to 100 mA.")
    u = s.ic("U4", (0, 0), left="VIN - ST", right="VOUT CE - NC", bottom="GND", w=9)
    a = s.put("C14", u["VIN"].left(9), "down")
    s.wire(a.start, u["VIN"])
    s.power(a.start)
    s.wire(u["CE"], u["CE"].right(1), u["VOUT"].right(1))
    b = s.put("C15", u["VOUT"].right(5), "down")
    s.wire(u["VOUT"], b.start)
    j = s.ic("J2", (30, 0), left="2 - 1 - 3 4 - 5 6", w=5)
    s.wire(b.start, j["2"])
    s.pair("D11", (42, 2), ends="1 2", joined="3", kind="tvs")
    s.note("U4 lets 3.3 V out to J2 and blocks it from coming back.\n"
           "D11 guards the two sensor wires from static.")

    s = p.section("rst", "4  Reset button", "Press to restart the program.")
    b = s.put("SW1", (0, 0), "down", pin="1")
    c = s.put("C12", b.start.right(9), "down")
    s.wire(b.start, c.start)
    s.label(s.wire(c.start, c.start.right(6)), "right")
    s.note("C12 stops noise from resetting the chip.")

    s = p.section("led", "6  User light", "On when pin PA5 is high.")
    s.chain((0, 0), ["R12", "D10"], gap=1)

    s = p.section("swd", "7  Debug header", "Not fitted. Solder one in to load a program.")
    s.ic("J3", (0, 0), right="1 - 2 - 3 - 4", w=4)
    s.put("C16", (11, 1), "down", pin="1")
    s.put("R13", (20, 1), "down", pin="1")
    s.pair("D13", (0, 13), ends="1 2", joined="3", kind="tvs")

    s = p.section("uart", "8  Serial port", "Not fitted. The readings come out on TX.")
    j = s.ic("J4", (0, 0), right="1 - 2 - 3 - 4", w=4)
    c = s.put("C17", j["2"].right(9), "down", pin="1")
    s.wire(j["2"], c.start)
    k = s.put("JP1", c.start.right(7), "right", pin="2")
    s.wire(c.start, k.start)
    s.power(s.wire(k.end, k.end.right(4)))
    s.pair("D12", (0, 13), ends="1 2", joined="3", kind="tvs")
    s.note("J4 pin 2 is not connected as made. Bridge JP1 to put 3.3 V on it.")
    p.rows(["mcu", (["sens", "pull", "rst"], "qw", ["led", "swd", "uart"])])
