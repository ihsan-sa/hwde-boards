"""Cover page of the USB buck board's schematic, drawn by schem_draw.py."""


def draw(p):
    p.title("USB microcontroller board",
            "PCB-0002-A.  An STM32F103 that runs from a USB port and talks to the computer over it.")

    s = p.section("pages", "Pages", "Click a box to open its page. A name on a wire is the same wire on every page.")
    u = s.sheet("usb", (0, 0), "USB socket", "Micro-B socket and the\nchip that takes static hits",
                right="USB_DP USB_DM", w=17)
    s.sheet("power", (15, 11), "3.3 V supply", "Turns 5 V from USB into 3.3 V.\nJoined by its supply symbols only", w=17)
    m = s.sheet("mcu", (30, 0), "Microcontroller", "STM32F103, crystal, button,\nlight and debug header",
                left="USB_DP USB_DM", w=17)
    for n in ("USB_DP", "USB_DM"):
        s.wire(u[n], m[n])
        s.name(u[n].right(4))
    a = p.section("how", "How it works", "Power goes left to right.")
    a.flow([("USB socket", "5 V"), ("Buck U2", "3.3 V, up to 2 A"), ("STM32 U1", "about 50 mA")])
    a.table([("Supply", "Made by", "Used by"), ("VBUS", "The USB port, 4.4 to 5.25 V", "U2, and U3 as its clamp level"),
             ("+3V3", "U2, 3.27 to 3.33 V", "U1, light, button, USB pull-up, pin 1 of J2"),
             ("GND", "The USB port", "Everything")])
    p.rows(["pages"], ["how"])
