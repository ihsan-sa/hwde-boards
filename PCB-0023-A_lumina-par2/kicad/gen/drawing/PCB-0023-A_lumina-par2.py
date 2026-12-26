"""Cover page of the LUMINA par driver's schematic, drawn by schem_draw.py."""

import math

VCC = 0.765 * (1 + 120 / 22)
PEAK = VCC * 1 / 4.9 / 5 / 0.25


def average(vo, drop=0.5):
    """LED current: the peak less half the ripple. The drivers page has the same sums, worked for a 12 V LED."""
    r = 56e3 * 750e3 / 806e3
    v = ((vo - drop) * 750 + (VCC - drop) * 56) / 806
    off = -r * 120e-12 * math.log(1 - 1.24 / v)
    return PEAK - (vo + drop) * off / 47e-6 / 2


def draw(p):
    p.title("LUMINA par light driver",
            "PCB-0023-A.  Runs one red, green, blue and white light from 24 V, with one data wire from light to light.")

    s = p.section("pages", "Pages", "Click a box to open its page. A name on a wire is the same wire on every page.")
    pwm = "PWM1 PWM2 PWM3 PWM4"
    a = s.sheet("power", (0, 0), "Supplies", "24 V in and out, its\nprotection, and 5 V", right="DIN_RAW DOUT_RAW", w=19)
    b = s.sheet("data", (37, 0), "Data", "Reads this light's four\nbrightness values", left="DIN_RAW DOUT_RAW", right=pwm, w=19)
    c = s.sheet("drivers", (74, 0), "LED drivers", "Four equal current\ndrivers, 700 mA each", left=pwm + " - EN_DRV", w=19)
    d = s.sheet("thermal", (37, 14), "Temperature", "Two sensors that stop\nthe light when too hot", right="EN_DRV", w=19)
    for x, y, names in ((a, b, "DIN_RAW DOUT_RAW"), (b, c, pwm)):
        for n in names.split():
            s.wire(x[n], y[n])
            s.name(x[n].right(5))
    k = c["EN_DRV"].left(5)
    s.wire(c["EN_DRV"], k, k.to_y(d["EN_DRV"]), d["EN_DRV"])
    s.name(d["EN_DRV"].right(3))

    s = p.section("how", "How it works", "Each light takes its own four values from the data wire and passes the rest on.")
    s.flow([("Data in", "J1, from WLED"), ("Decoder U3", "WS2814C"), ("Gate U4, U5", "PWM1 to PWM4"), ("Shunt transistor", "on = LED dark")])
    s.flow([("24 V", "J1, 20 to 28 V"), ("Driver chip", "LM3409HV"), ("Coil", "0.81 A at the peaks"), ("LED", "about 0.7 A, on J3")])
    s.table([("Channel", "Colour", "Driver", "Dimmed by"), ("1", "Red", "U11", "PWM1"), ("2", "Green", "U12", "PWM2"),
             ("3", "Blue", "U13", "PWM3"), ("4", "White", "U14", "PWM4")], side="right")
    s.table([("What makes it dark", "How"),
             ("No data since power-up", "R14 to R17 keep PWM1 to PWM4 high"),
             ("LED sensor above about 86 C", "U7 pulls EN_DRV low"),
             ("This board above about 86 C", "U8 pulls EN_DRV low"),
             ("LED sensor unplugged or shorted", "U7 pulls EN_DRV low"),
             ("24 V supply below about 13.5 V", "The driver chips stop")], side="right")
    s = p.section("cur", "LED current", f"{average(2):.2f} A into a 2 V LED, {average(3.2):.2f} A into a 3.2 V LED. Worked out, not measured.")
    xs = [2 + 0.25 * i for i in range(41)]
    s.plot([(xs, [average(x) for x in xs], "average")], x="LED voltage, V", y="LED current, A", size=(44, 9), ylim=(0.5, 0.8),
           points=[(6, average(6), f"6 V: {average(6):.2f} A"), (11, average(11), f"11 V: {average(11):.2f} A")])
    p.rows(["pages"], ["how"], ["cur"])
