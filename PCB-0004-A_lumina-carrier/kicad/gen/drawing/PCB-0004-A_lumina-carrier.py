"""Cover page of the LUMINA carrier's schematic, drawn by schem_draw.py."""


def draw(p):
    p.title("LUMINA carrier",
            "PCB-0004-A.  Takes power and data from one network cable, and runs a light board plugged in on top.")

    s = p.section("pages", "Pages", "Click a box to open its page. A name on a wire is the same wire on every page.")
    net = "ETH_TXP ETH_TXN ETH_RXP ETH_RXN ETH_LED_LINK ETH_LED_ACT"
    spi = "ETH_SCLK ETH_MOSI ETH_MISO ETH_CSn ETH_INTn ETH_RSTn"
    out = "PWM0 PWM1 PWM2 PWM3 PWM4 PWM5 PWM6 PWM7 - DSPI_SCK DSPI_MOSI DSPI_MISO DSPI_CSn - I2C_SCL I2C_SDA - ADC0 ADC1 ID_ADC"
    a = s.sheet("poe", (0, 0), "Network socket and PoE", "RJ45 socket, and the chip that\nasks the switch for power", right=net + " - T2P CDB", w=20)
    b = s.sheet("eth", (36, 0), "Ethernet", "W5500 chip, joined to the\ncontroller by SPI", left=net, right=spi, w=17)
    c = s.sheet("mcu", (68, 0), "Controller", "ESP32-S3 module that runs\nthe light board", left=spi + " - - - - - - - IMON ENABLE FAULT T2P", right=out, w=17)
    d = s.sheet("expansion", (100, 0), "Light board connectors", "Power and signals to\nthe light board", left=out + " - ENABLE FAULT", w=19)
    e = s.sheet("pwr", (36, 13), "Supplies", "12 V, 3.3 V and\nthe switched 48 V", left="CDB", right="IMON ENABLE FAULT", w=17)
    for x, y, names, far in ((a, b, net, 4), (b, c, spi, 4), (c, d, out, 4)):
        for n in names.replace("- ", "").split():
            s.wire(x[n], y[n])
            s.name(x[n].right(far))

    s.wire(a["CDB"], a["CDB"].right(6), a["CDB"].right(6).to_y(e["CDB"]), e["CDB"])
    s.name(a["CDB"].right(1))
    for n in ("IMON", "ENABLE", "FAULT"):
        s.wire(e[n], c[n])
        s.name(e[n].right(4))

    s = p.section("how", "How it works", "The network switch at the other end of the cable is the only power source. Nothing here is isolated from the cable.")
    s.flow([("Network cable", "37 to 57 V"), ("Bridges D2, D3", "V48_RAW"), ("PoE chip U1", "asks for power"), ("Buck U20", "12 V"), ("Buck U21", "3.3 V")])
    s.flow([("V48_RAW", "37 to 57 V"), ("Safety switch U22", "off until ENABLE"), ("+48V_SW", "connector J3"), ("Light board", "strobe or colour light")])
    s.table([("Supply", "Made by", "Used by"),
             ("V48_RAW", "The cable, through D2 or D3", "Buck U20, safety switch U22"),
             ("+48V_SW", "U22, when ENABLE is high", "Light board"),
             ("+12V", "U20", "Buck U21, light board"),
             ("+3V3", "U21", "Everything digital, light board"),
             ("V48_RTN", "The cable's minus wire, before U1's switch", "PoE page only")])
    s.table([("For the light board", "PoE Class 3, as fitted", "PoE Class 4"),
             ("+48V_SW", "0.25 A", "0.50 A"), ("+12V", "0.75 A", "1.25 A"), ("+3V3", "0.25 A", "0.25 A"),
             ("All together", "8.5 W", "18.5 W")], side="right")
    p.rows(["pages"], ["how"])
