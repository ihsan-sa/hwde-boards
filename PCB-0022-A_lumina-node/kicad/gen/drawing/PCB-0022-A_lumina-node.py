"""Cover page of the Wi-Fi light controller's schematic, drawn by schem_draw.py."""


def draw(p):
    p.title("Wi-Fi light controller",
            "PCB-0022-A, LUMINA node.  Dims four 12 to 24 V light strips and drives two strips of addressable pixels, over Wi-Fi.")

    s = p.section("pages", "Pages", "Click a box to open its page. A name on a wire is the same wire on every page.")
    names = "CH1 CH2 CH3 CH4 - PIX1_IN PIX2_IN"
    s.sheet("power", (0, 0), "Power", "Input fuse and protection, 5.3 V\nand 3.3 V supplies. Joined by its\nsupply symbols only", w=19)
    a = s.sheet("main", (27, 0), "Controller and USB", "ESP32 module, USB socket,\nbuttons and light", right=names, w=19)
    b = s.sheet("outputs", (60, 0), "Light outputs", "Four dimmed channels and\ntwo pixel outputs", left=names, w=19)
    for n in names.replace("- ", "").split():
        s.wire(a[n], b[n])
        s.name(a[n].right(4))

    s = p.section("how", "How it works", "The module gets colours over Wi-Fi, with the WLED program, and switches the light supply on and off fast to dim it.")
    s.flow([("Terminal J1", "12 to 24 V, 12 A"), ("Fuse F1", "15 A, 58 V blade"), ("Reverse guard Q1", "VIN"),
            ("Channels, pixels", "12 A in all")])
    s.flow([("VIN", "12 to 24 V"), ("Buck U3", "5.3 V"), ("Diode D3, or D4 from USB", "+5V"), ("Regulator U4", "3.3 V"), ("ESP32 U1", "0.5 A peak")])
    s.table([("Supply", "Made by", "Used by"),
             ("VIN", "J1, through F1 and Q1", "Channel and pixel terminals, buck U3"),
             ("5V_BUCK", "U3, 5.28 V", "Gate drivers U7 and U9, diode D3"),
             ("+5V", "D3 from the buck, or D4 from USB", "Regulator U4, pixel buffer U8"),
             ("+3V3", "U4", "Module, USB chip, lights, pull-ups"),
             ("VBUS", "The USB port", "Diode D4, so the module can be programmed with no 24 V")])
    s.table([("Output", "Terminal", "ESP32 pin", "Limit"),
             ("CH1", "J3", "IO32", "5 A"), ("CH2", "J4", "IO33", "5 A"), ("CH3", "J5", "IO25", "5 A"), ("CH4", "J6", "IO26", "5 A"),
             ("PIX1", "J7", "IO16", "5 A"), ("PIX2", "J8", "IO17", "5 A"), ("All together", "", "", "12 A")], side="right")
    p.rows(["pages"], ["how"])
