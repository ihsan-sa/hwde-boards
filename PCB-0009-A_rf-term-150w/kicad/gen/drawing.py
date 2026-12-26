"""How the RF load schematic is drawn: schem_draw.py runs draw(p). The nets come from the sheet itself."""
import math


def draw(p):
    p.title("50 ohm, 150 W RF load",
            "PCB-0009-A.  Takes in up to 150 W of radio power, DC to 25 MHz, and turns it into heat.")

    s = p.section("load", "1  Input, trimmer and load", "The power comes in at J1 and ends in R1. C1 fine-tunes the match.")
    j = s.ic("J1", (0, 0), right="1 - 2", w=5)
    c = s.put("C1", j["1"].right(9), "down")
    r = s.put("R1", j["1"].right(18), "down")
    s.wire(j["1"], c.start, r.start)
    s.name(j["1"].right(3))
    s.note("Voltage = sqrt(150 W x 50) = 86.6 V rms, 122.5 V peak\n"
           "Current = 86.6 / 50 = 1.73 A rms\n"
           "Copper gaps are 0.8 mm because of that peak voltage.", "At full power")
    s.note("R1 bolts to a heatsink you supply.\nThe board does not carry its heat.\n\n"
           "The wiring adds about 19.5 nH in series.\nCancelling that takes 7.8 pF. The board has\nabout 5.4 pF of its own, so C1 adds the\nother 2.4 pF. C1 goes from 1 to 30 pF.\n\n"
           "Turn C1 for the least reflection at 25 MHz.\nDo it at low power, 10 dBm or less,\nnever at 150 W.",
           "How to use it", side="right")

    s = p.section("match", "2  Why R1 is measured before it is fitted", "C1 can't fix a wrong resistance, only the wiring's reactance.")
    rs = [50.4 + 0.1 * i for i in range(57)]
    loss = lambda r: -20 * math.log10((r - 50) / (r + 50))
    s.plot([(rs, [loss(r) for r in rs], "")], x="R1, ohm", y="Return loss, dB", size=(20, 9), ylim=(20, 50),
           title="Best case for each value of R1",
           points=[(51.0, loss(51), "51 ohm: 40 dB"), (52.5, loss(52.5), "52.5 ohm: 32 dB")])
    s.note("Return loss = 20 log ((R1 + 50) / (R1 - 50))\nThe board has to reach 26 dB at 25 MHz,\nso R1 must stay under about 55 ohm.", side="right")

    s = p.section("holes", "3  Mounting holes", "M3 screws. All three are grounded.")
    for k, h in enumerate(("H1", "H2", "H3")):
        s.put(h, (7 * k, 0), "up")

    a = p.about("How it works")
    a.flow([("Power in", "up to 150 W"), ("C1", "tunes the match"), ("R1", "50 ohm"), ("Heatsink", "you supply it")])
    p.rows(["load"], ["match", "holes"])
