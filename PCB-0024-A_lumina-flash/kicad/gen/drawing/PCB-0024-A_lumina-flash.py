"""Cover page of the LUMINA flash driver's schematic, drawn by schem_draw.py."""


def draw(p):
    p.title("LUMINA flash driver",
            "PCB-0024-A.  Fires four big white LEDs in series at 14 A for about 10 ms, from capacitors it fills from 24 V.")

    s = p.section("pages", "Pages", "Click a box to open its page. A name on a wire is the same wire on every page.")
    data = "DIN_RAW DOUT_RAW"
    guard = "DIN_BUF FIRE PULSE NTC_B"
    a = s.sheet("power", (0, 0), "Supplies", "24 V in and out, its\nprotection, 12 V and 5 V", right=data + " - BLEED_HOLD", w=19)
    b = s.sheet("data", (37, 0), "Data", "Reads this light's data\nand asks for a flash", left=data, right="PWM_REF RUN NTC_E - " + guard, w=19)
    c = s.sheet("pulse", (74, 0), "Flash current", "Two equal channels,\n7 A each", left="PWM_REF RUN NTC_E", w=19)
    d = s.sheet("charger", (37, 17), "Charger", "Fills the capacitors\nto about 23 V", left="BLEED_HOLD", right="LED_ABSENT CHG_EN BANK_DIV", w=19)
    e = s.sheet("guards", (74, 13), "Guards", "Hardware that can\nstop a flash", left=guard + " RUN NTC_E - LED_ABSENT CHG_EN BANK_DIV", w=19)
    for x, y, names in ((a, b, data), (b, c, "PWM_REF RUN NTC_E")):
        for n in names.split():
            s.wire(x[n], y[n])
            s.name(x[n].right(5))
    for x, side, names in ((a, "right", "BLEED_HOLD"), (d, "left", "BLEED_HOLD"), (b, "right", guard), (d, "right", "LED_ABSENT CHG_EN BANK_DIV"),
                           (e, "left", guard + " RUN NTC_E LED_ABSENT CHG_EN BANK_DIV")):
        for n in names.split():
            s.label(s.wire(x[n], getattr(x[n], side)(2)), side)

    s = p.section("how", "How it works", "The capacitors fill slowly between flashes and empty fast into the LEDs.")
    s.flow([("24 V", "J1"), ("Charger", "1.7 A on average"), ("Capacitors", "60 mF at 23 V"), ("LEDs", "14 A, on J3"), ("Q20 and Q21", "7 A each")])
    s.flow([("Data in", "J1, from WLED"), ("Controller U5", "asks with FIRE"), ("Timer U21", "9.9 ms"), ("RUN", "every guard agrees"), ("Q20 and Q21", "on")])
    s = p.section("stop", "What stops a flash", "None of these needs the controller's program.")
    s.table([("What happens", "What acts", "Result"),
             ("The flash has lasted 9.9 ms", "U21", "LED off"),
             ("The LED is still on after 22.9 ms", "U24", "LED off"),
             ("No data for 66 ms", "U21, U24", "LED off"),
             ("LEDs or board above 81 C", "U23", "LED off until 72 C"),
             ("LED plug pulled out", "U23", "LED off, capacitors emptied"),
             ("Under 530 ms since the last flash", "U22, only with JP1 closed", "No new flash")])
    p.rows(["pages"], ["how", "stop"])
