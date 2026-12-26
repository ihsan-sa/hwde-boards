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
    u = s.ic("U3", (0, 0), left="SDA - SCL", right="VDD - VSS - EP", w=9)
    c = s.put("C13", u["VDD"].right(4), "down")
    s.power(s.wire(u["VDD"], c.start))

    s = p.section("pull", "3  Pull-ups", "Hold both sensor wires high.")
    r = s.bank((0, 0), ["R10"])
    q = s.put("R11", (9, 0), "down", pin="2")
    s.label(s.wire(q.end, q.end.down(1)), "right")

    s = p.section("qw", "4  Qwiic connector", "For more sensor boards, up to 100 mA.")
    s.ic("J2", (0, 0), right="2 - 1 - 3 4 - 5 6", w=5)

    s = p.section("rst", "5  Reset button", "Press to restart the program.")
    b = s.put("SW1", (0, 0), "down", pin="1")
    c = s.put("C12", b.start.right(9), "down")
    s.wire(b.start, c.start)
    s.label(s.wire(c.start, c.start.right(6)), "right")
    s.note("C12 stops noise from resetting the chip.")

    s = p.section("led", "6  User light", "On when pin PA5 is high.")
    s.chain((0, 0), ["R12", "D10"], gap=1)

    s = p.section("swd", "7  Debug header", "Not fitted. Solder one in to load a program.")
    s.ic("J3", (0, 0), right="1 - 2 - 3 - 4", w=4)
    s.put("R13", (14, 0), "down", pin="1")

    s = p.section("uart", "8  Serial port", "Not fitted. The readings come out on TX.")
    s.ic("J4", (0, 0), right="1 - 2 - 3 - 4", w=4)
    p.rows(["mcu", (["sens", "pull"], ["qw", "rst"], ["led", "swd", "uart"])])
