"""USB page of the USB buck board, drawn by schem_draw.py."""


def draw(p):
    p.title("USB socket", "Where power and data come in, and what protects them.")

    s = p.section("socket", "1  Micro-B socket", "Power from the computer, and one pair of data wires.")
    j = s.ic("J1", (0, 0), right="VBUS - D- D+ - ID GND", bottom="6 7 8 9", w=9)
    s.power(s.wire(j["VBUS"], j["VBUS"].right(3)))
    s.note("ID stays open: this board is always the device,\nnever the host.\n"
           "Pins 6 to 9 are the metal shell, tied to ground.", side="below")

    s = p.section("esd", "2  Static protection", "Clamps both data wires before a hit reaches the microcontroller.")
    u = s.ic("U3", (0, 0), left="1 - 3", right="6 - 4", top="VBUS", bottom="GND", w=9)
    s.power(u["VBUS"].up(0))
    s.note("The data wires run through the chip: in on pins 1 and 3,\nout on 6 and 4. "
           "Each pair of pins is one wire inside.\n"
           "One chip guards both wires, so both carry the same\nsmall capacitance (USB allows 10 % difference).", side="right")
    p.rows(["socket", "esd"])
