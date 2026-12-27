"""Controller page of the LUMINA carrier, drawn by schem_draw.py."""


def draw(p):
    p.title("Controller", "The ESP32-S3 module that drives the light board and talks to the network.")

    s = p.section("mod", "1  ESP32-S3 module", "8 MB of flash and the Wi-Fi antenna are inside. Pins with a cross are left open on purpose.")
    u = s.ic("U30", (0, 0), left="2 - - - - 3 27 - 37 36 - 24 - 25 - 12 39 38 17 - 10 11 - 15 - 13 14 16 26",
             right="4 5 6 7 8 9 28 31 - 32 33 34 35 - 20 19 21 18 22 23 - 29 30", bottom="1 40 41", w=20)
    c = s.bank(u["2"].left(62), ["C80", "C84", "C81", "C82", "C83"])
    s.wire(c[-1].start, u["2"])
    s.power(c[0].start)
    s.put("R106", s.wire(u["15"], u["15"].left(8)), "down", text="left")
    s.name(u["15"].left(6))
    s.table([("Pins", "Job"),
             ("PWM0 to PWM7", "Dim the light board's channels, 9.8 kHz and 13 bits as set at first"),
             ("DSPI", "SPI to the light board, 26 MHz at most"),
             ("ETH", "SPI to the network chip"),
             ("ADC0, ADC1", "Two voltages from the light board"),
             ("ID_ADC", "Tells which light board is fitted"),
             ("IMON", "The light board's 48 V current"),
             ("T2P", "Low when the switch offers Class 4 power")], side="right")
    s.note("C80 to C84 carry the Wi-Fi's current peaks, up to 0.5 A.\nR106 gives IO3 a fixed level at start, as it has no pull inside.\nThe program must never let the module sleep:\nthe switch cuts the power when the board draws too little.", side="right")

    s = p.section("reset", "2  Reset", "Starts the module once 3.3 V is steady.")
    r = s.put("R100", (0, 0), "down", pin="2")
    m = s.wire(r.end, r.end.down(1))
    s.put("C85", m, "down")
    s.label(s.wire(m, m.right(3)), "right")
    s.note("10k x 1 uF = 10 ms.")

    s = p.section("boot", "3  Program mode", "Hold SW1 while the module starts.")
    r = s.put("R101", (0, 0), "down", pin="2")
    m = s.wire(r.end, r.end.down(1))
    s.put("SW1", m, "down")
    s.label(s.wire(m, m.right(3)), "right")
    s.note("BOOT high at start: run the program.\nBOOT low at start: load a new one.")

    s = p.section("prog", "4  Programming header", "For a USB-to-serial adapter.")
    s.ic("J2", (0, 0), right="2 - 3 4 - 5 6 - 1", w=14)
    s.note("Danger: this board isn't isolated from the network\ncable. Unplug the cable first, or use an isolated\nadapter.")

    s = p.section("light", "5  Status light", "On when STATUS is high.")
    c = s.chain((0, 0), ["R102", "D30"], gap=1)
    s.label(c[0].start, "right")
    s.note("(3.3 V - 2.8 V) / 330R = 1.5 mA.")

    s = p.section("prot", "6  Pin protection", "These wires leave the board or come from the 48 V switch.")
    for y, r, d in ((0, "R103", "D31"), (8, "R104", "D32"), (16, "R105", None)):
        q = s.put(r, (0, y), "right", text="above")
        s.label(s.wire(q.start, q.start.left(1)), "left")
        e = s.wire(q.end, q.end.right(6))
        if d:
            s.put(d, e, "down", pin="1")
            s.label(s.wire(e, e.right(3)), "right")
        else:
            s.label(e, "right")
    s.note("The 1k resistors limit the current, and D31 and D32\nclamp static, if a wrong wire touches the connector.\nENABLE still reaches 3.3 V x 10k / 11k = 3.0 V.\nThe 48 V switch needs 2.0 V.")
    p.rows(["mod"], ["reset", "boot", "prog", "light", "prot"])
