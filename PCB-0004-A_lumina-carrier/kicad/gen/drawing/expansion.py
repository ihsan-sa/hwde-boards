"""Light board connectors page of the LUMINA carrier, drawn by schem_draw.py."""


def draw(p):
    p.title("Light board connectors", "The light board plugs onto J3 for power and J4 for signals.")

    s = p.section("pow", "1  Power connector", "48 V is on this connector only.")
    j = s.ic("J3", (0, 0), left="1 3 5 - - 9 11 - - 12 14", right="2 4 6 7 8 10 13", w=17)
    a = j["1"].left(2)
    s.wire(j["1"], a, a.to_y(j["5"]), j["5"])
    s.wire(j["3"], a.to_y(j["3"]))
    s.power(s.wire(a, a.left(2.5)))
    s.table([("Supply", "Class 3", "Class 4"), ("+48V_SW", "0.25 A", "0.50 A"), ("+12V", "0.75 A", "1.25 A"), ("+3V3", "0.25 A", "0.25 A"),
             ("In all", "8.5 W", "18.5 W")])
    s.note("A plug fitted one row off on J4 can't\nput 48 V on a signal pin.")

    s = p.section("sig", "2  Signal connector", "All signals are 3.3 V.")
    s.ic("J4", (0, 0), left="1 2 5 6 7 8 11 12 - 3 4 9 10 13", right="14 15 16 17 - 18 19 - 20 21 22 - 23 24", w=18)
    s.table([("Signal", "What it does"),
             ("PWM0 to PWM7", "Dim the light board's channels"),
             ("DSPI, I2C", "SPI to 26 MHz, and I2C for sensors"),
             ("ADC0, ADC1", "Two voltages for the controller to read"),
             ("ID_ADC", "Tells which light board it is"),
             ("ENABLE", "High turns the 48 V on"),
             ("FAULT", "Either board pulls it low on a fault")])

    s = p.section("pull", "5  Pull-ups", "The light board needs none of its own.")
    for x, r in ((0, "R130"), (13, "R131"), (26, "R132")):
        q = s.put(r, (x, 0), "down", pin="2")
        s.label(s.wire(q.end, q.end.down(1)), "right")
    s.note("FAULT is shared: the 48 V switch and the light board\ncan each pull it low.")

    s = p.section("ana", "3  Protected inputs", "Three voltages from the light board to the controller.")
    for y, r, d in ((0, "R136", "D41"), (6.5, "R137", "D42"), (15, "R135", "D40")):
        q = s.put(r, (0, y), "right", text="above", pin="1")
        a = s.wire(q.start, q.start.left(4.5))
        if r == "R135":
            s.put("R134", s.wire(a, a.up(1)), "up", text="left")
        s.label(s.wire(a, a.left(1)), "left")
        e = s.wire(q.end, q.end.right(5))
        s.put(d, e, "down", pin="1")
        s.label(s.wire(e, e.right(2)), "right")
    s.note("1k limits the current and the diode clamps static,\nif a wrong wire touches the connector.")

    s = p.section("id", "4  Which light board is it?", "Each light board has one resistor from ID_ADC_CONN to GND. With R134 it sets a voltage.")
    s.table([("Resistor", "Voltage", "Light board"),
             ("2.7k", "3.3 V x 2.7k / 12.7k = 0.70 V", "Strobe"),
             ("4.7k", "3.3 V x 4.7k / 14.7k = 1.06 V", "Colour light"),
             ("none", "above 2.9 V", "Not fitted: 48 V stays off"),
             ("short", "below 0.15 V", "Fault: 48 V stays off")])

    s = p.section("hole", "6  Hole", "For an M3 screw, between J3 and J4.")
    s.mark("H5", (0, 0))
    p.rows(["pow", "sig", "ana"], ["id", "pull", "hole"])
