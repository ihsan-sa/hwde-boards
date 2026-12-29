"""Cover page of the ESP32-C3 sensor node's schematic, drawn by schem_draw.py."""


def draw(p):
    p.title("ESP32-C3 sensor node",
            "PCB-0020-B.  A small Wi-Fi and Bluetooth board that reads air temperature, humidity and pressure, from USB or a battery.")

    s = p.section("pages", "Pages", "Click a box to open its page. A name on a wire is the same wire on every page.")
    names = "USB_DP USB_DM - VBAT_SENSE"
    a = s.sheet("power", (0, 0), "Power", "USB-C socket, current limit, charger,\nbattery guard and 3.3 V supply", right=names, w=19)
    b = s.sheet("main", (33, 0), "Radio module and sensor", "ESP32-C3 module, buttons, light,\nsensor and connectors", left=names, w=19)
    for n in ("USB_DP", "USB_DM", "VBAT_SENSE"):
        s.wire(a[n], b[n])
        s.name(a[n].right(4))

    s = p.section("how", "How it works", "Power goes left to right. USB runs the board and charges the cell. Without USB, the cell takes over.")
    s.flow([("USB-C or battery", "5 V or 3.0 to 4.2 V"), ("Limit U6 or guard Q2", "+5V or VBAT"), ("Switch-over U7", "VSYS"), ("Regulator U3", "3.3 V, up to 600 mA"),
            ("ESP32-C3 U1", "up to 350 mA while sending")])
    s.table([("Supply", "Made by", "Used by"),
             ("VBUS", "The USB port, 4.75 to 5.5 V", "Current limit U6"),
             ("+5V", "U6, up to 0.7 A", "Charger U2, switch-over U7, pad 1 of J5"),
             ("VBAT", "The lithium cell, 3.0 to 4.2 V", "Switch-over U7, battery reading"),
             ("VSYS", "U7, from +5V or VBAT", "Regulator U3 only"),
             ("+3V3", "U3", "Module, sensor, light, pull-ups, Qwiic socket through U8, pad 4 of J5"),
             ("GND", "The USB port and the cell", "Everything")])
    p.rows(["pages"], ["how"])
