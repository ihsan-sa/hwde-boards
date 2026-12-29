"""Cover page of the temperature and humidity sensor's schematic, drawn by schem_draw.py."""


def draw(p):
    p.title("Temperature and humidity sensor",
            "PCB-0015-B.  Runs from a USB-C socket and sends its readings over a serial port.")

    s = p.section("pages", "Pages", "Click a box to open its page. The two pages are joined by their supply symbols only.")
    s.sheet("power", (0, 0), "3.3 V supply", "USB-C socket, protection\nand the 3.3 V regulator", w=17)
    s.sheet("main", (27, 0), "Sensor and microcontroller", "STM32G030, SHT40 sensor, button,\nlight and three connectors", w=17)

    a = p.section("how", "How it works", "Power goes left to right.")
    a.flow([("USB-C", "5 V"), ("Regulator U1", "3.3 V"), ("STM32 U2", "reads the sensor"), ("Serial port J4", "readings out")])
    a.table([("3.3 V is used by", "At most"), ("STM32 U2", "2.5 mA"), ("Sensor U3 with its heater on", "75 mA"),
             ("Both lights", "9 mA"), ("Boards plugged into J2", "100 mA")])
    p.rows(["pages"], ["how"])
