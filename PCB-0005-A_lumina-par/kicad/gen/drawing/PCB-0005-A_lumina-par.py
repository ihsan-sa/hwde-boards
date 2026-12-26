"""Cover page of the LUMINA colour light board's schematic, drawn by schem_draw.py."""


def draw(p):
    p.title("LUMINA colour light board",
            "PCB-0005-A.  Plugs onto the LUMINA carrier and dims four groups of LEDs: red, green, blue and white.")

    s = p.section("pages", "Pages", "Click a box to open its page. A name on a wire is the same wire on every page.")
    en = "DRV_EN0 DRV_EN1 DRV_EN2 DRV_EN3"
    sh = "SHUNT0 SHUNT1 SHUNT2 SHUNT3"
    led = "LED0_A LED1_A LED2_A LED3_A"
    a = s.sheet("control", (0, 0), "Signals and safety gate", "Signal connector, and the logic\nthat can stop all four colours",
                left="ADC0 ADC1", right=en + " - " + sh + " - EN_OK FAULT", w=21)
    b = s.sheet("drivers", (39, 0), "LED drivers", "Four equal current drivers,\none for each colour", left=en + " - " + sh, right=led, w=19)
    c = s.sheet("led_if", (76, 0), "LED connector", "The cable to the LEDs and\ntheir temperature sensor", left=led + " - - NTC_LED", w=19)
    d = s.sheet("power", (39, 15), "Supplies", "Power connector, and a\n48 V switch, not fitted", left="EN_OK", w=19)
    e = s.sheet("thermal", (76, 13), "Temperature", "Two sensors that stop the\nlight when it is too hot", left="NTC_LED FAULT ADC0 ADC1", w=19)
    for x, y, names in ((a, b, en + " " + sh), (b, c, led)):
        for n in names.split():
            s.wire(x[n], y[n])
            s.name(x[n].right(5))
    k = a["EN_OK"].right(9)
    s.wire(a["EN_OK"], k, k.to_y(d["EN_OK"]), d["EN_OK"])
    s.name(a["EN_OK"].right(2))
    k = c["NTC_LED"].left(5)
    s.wire(c["NTC_LED"], k, k.to_y(e["NTC_LED"]), e["NTC_LED"])
    s.name(e["NTC_LED"].left(4.5))
    s.label(a["FAULT"], "right")
    for q in (a["ADC0"], a["ADC1"], e["FAULT"], e["ADC0"], e["ADC1"]):
        s.label(q, "left")

    s = p.section("how", "How it works", "The carrier sends one dimming signal for each colour. A set current runs through each LED group.")
    s.flow([("Carrier", "PWM0 to PWM3"), ("Gate U202", "stops on a fault"), ("Shunt transistor", "on = LEDs dark"),
            ("LED group", "off this board, on J5")])
    s.flow([("+12V", "from the carrier"), ("Driver chip", "TPS92515HV"), ("Coil", "320 mA at the peaks"), ("LED group", "about 0.27 A on average")])
    s.table([("Channel", "Colour", "Driver", "Dimmed by"),
             ("0", "Red", "U301", "PWM0"), ("1", "Green", "U321", "PWM1"),
             ("2", "Blue", "U341", "PWM2"), ("3", "White", "U361", "PWM3")], side="right")
    s.table([("What stops the light", "How"),
             ("ENABLE is low, or no carrier", "R201 holds ENABLE low"),
             ("LEDs above about 90 C", "U401 pulls FAULT low"),
             ("This board above about 110 C", "U401 pulls FAULT low"),
             ("LED sensor unplugged or shorted", "U401 pulls FAULT low"),
             ("A fault on the carrier", "The carrier pulls FAULT low")], side="right")
    p.rows(["pages"], ["how"])
