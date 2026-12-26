"""Microcontroller page of the USB buck board, drawn by schem_draw.py."""


def draw(p):
    p.title("Microcontroller", "STM32F103C8T6, and what it needs around it.")

    s = p.section("mcu", "1  STM32 pins", "Pins with a cross are free.")
    s.ic("U1", (0, 0), left="NRST BOOT0 - 5 6 - 2 3 4 - 18 19 20 39 40 41 42 43 45 46 21 22 25 26 27 28",
         right="10 11 12 13 14 15 16 17 29 30 31 32 33 - 34 37 38", w=18)

    s = p.section("supply", "2  STM32 power", "U1 is one chip, drawn in two parts. One 100 nF capacitor beside each supply pin, and one larger one for the chip.")
    u = s.ic("U1", (0, 0), left="VDD_1 VDD_2 VDD_3 VBAT - VDDA", right="VSS_1 VSS_2 VSS_3 - VSSA", w=9)
    c = s.bank((19, 0), ["C12", "C13", "C14", "C16", "C15"])
    s.power(c[0].start)
    c = s.bank((19, 7), ["C17", "C18"])
    s.power(c[0].start)
    s.text((36, 8), "C17 and C18 sit at VDDA,\nthe supply of the analog part.")

    s = p.section("clock", "3  8 MHz crystal", "USB needs it: the chip's own oscillator isn't exact enough.")
    y = s.put("Y1", (5, 0), "right")
    a = s.put("C10", s.wire(y.start, y.start.left(2)), "down", text="left")
    b = s.put("C11", s.wire(y.end, y.end.right(2)), "down")
    s.label(a.start, "left")
    s.label(b.start, "right")
    s.note("Load on the crystal = 22 / 2 + about 5 pF of board = 16 pF.\nThe crystal is rated for 20 pF. "
           "So it runs slightly\nfast, far inside the 2500 ppm USB allows.")

    s = p.section("start", "6  Reset and boot", "Both pins sit at a safe level on their own.")
    c = s.put("C19", (0, 0), "down")
    s.label(c.start, "right")
    r = s.put("R3", (12, 0), "down")
    s.label(r.start, "right")
    s.note("C19 keeps noise off the reset pin.\nR3 holds BOOT0 low, so the chip always\nstarts the program in its flash.")

    s = p.section("button", "7  Button", "Reads low while pressed.")
    r = s.put("R2", (0, 0), "down")
    b = s.put("SW1", s.wire(r.end, r.end.down(1)), "down")
    s.label(r.end.down(1), "right")

    s = p.section("light", "8  Light", "On when pin PC13 is low.")
    c = s.chain((0, 0), ["R1", "D1"], gap=1)
    s.label(s.wire(c[1].end, c[1].end.down(1)), "right")
    s.note("(3.3 - 1.9) V / 1 k = 1.4 mA\nPC13 may sink 3 mA at most.")

    s = p.section("pullup", "4  USB pull-up", 'Says "a full-speed device is here".')
    r = s.put("R4", (0, 0), "down")
    s.label(r.end, "right")
    s.note("The STM32 has no pull-up\ninside. USB asks for\n1.5 k on D+.")

    s = p.section("debug", "5  Debug header", "For an ST-Link programmer.")
    s.ic("J2", (0, 0), right="1 - 2 - 3 - 4", w=4)
    s.note("Pin 1 only tells the programmer the voltage.\nDon't power the board through it.")

    p.rows(["mcu", ("supply", ["clock", "pullup", "debug"])], ["start", "button", "light"])
