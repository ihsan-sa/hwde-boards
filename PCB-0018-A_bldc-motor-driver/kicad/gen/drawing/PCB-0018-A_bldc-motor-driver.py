"""How the first sheet is drawn: schem_draw.py runs draw(p). The nets come from the sheet itself."""


def draw(p):
    p.title("BLDC motor driver", "Turns a 10 to 28 V supply into three-phase power for one brushless motor. Design goal: 10 A rms in each phase, 20 A peak.")

    s = p.section("pages", "Pages", "Click a box to open its page. A name on a wire is the same wire on every page.")
    s.sheet("power_in", (60, 0), "Power in", "Supply pads, reverse protection,\nbulk capacitors", w=17)
    rg = s.sheet("regulators", (92, 0), "Regulators", "Make 5 V, 12 V and 3.3 V\nfrom the supply", right="VDDA", w=17)
    gd = s.sheet("gate_driver", (60, 10), "Gate driver", "Turns logic signals into\nMOSFET gate drive",
                 left="INHA INLA INHB INLB INHC INLC", right="GHA PHASE_A GLA - GHB PHASE_B GLB - GHC PHASE_C GLC", w=17)
    ps = s.sheet("power_stage", (92, 10), "Power stage", "Six MOSFETs, current shunts,\nmotor pads",
                 left="GHA PHASE_A GLA - GHB PHASE_B GLB - GHC PHASE_C GLC",
                 right="ISNS_A_P ISNS_A_N - ISNS_B_P ISNS_B_N - ISNS_C_P ISNS_C_N", w=17)
    se = s.sheet("sensing", (125, 10), "Sensing", "Measures currents, voltages\nand temperature",
                 left="ISNS_A_P ISNS_A_N - ISNS_B_P ISNS_B_N - ISNS_C_P ISNS_C_N - PHASE_A PHASE_B PHASE_C",
                 right="ISENSE_A ISENSE_B ISENSE_C - VSENSE_A VSENSE_B VSENSE_C - VBUS_SENSE NTC", w=17)
    mc = s.sheet("mcu", (30, 10), "Microcontroller", "Reads the sensors, then sets\nthe six gate signals",
                 left="UART_TX UART_RX - HALL_A HALL_B HALL_C - ENC_A ENC_B ENC_Z - ISENSE_A ISENSE_B ISENSE_C - VSENSE_A VSENSE_B VSENSE_C - VBUS_SENSE NTC VDDA",
                 right="INHA INLA INHB INLB INHC INLC", w=17)
    io = s.sheet("io", (0, 10), "Connectors", "Command plug and motor\nsensor plug",
                 right="UART_TX UART_RX - HALL_A HALL_B HALL_C - ENC_A ENC_B ENC_Z", w=17)
    for a, b, names in ((io, mc, "UART_TX UART_RX HALL_A HALL_B HALL_C ENC_A ENC_B ENC_Z"),
                        (mc, gd, "INHA INLA INHB INLB INHC INLC"),
                        (gd, ps, "GHA PHASE_A GLA GHB PHASE_B GLB GHC PHASE_C GLC"),
                        (ps, se, "ISNS_A_P ISNS_A_N ISNS_B_P ISNS_B_N ISNS_C_P ISNS_C_N")):
        for n in names.split():
            s.wire(a[n], b[n])
            s.name(a[n].right(4))
    for n in "ISENSE_A ISENSE_B ISENSE_C VSENSE_A VSENSE_B VSENSE_C VBUS_SENSE NTC".split():
        s.name(s.wire(se[n], se[n].right(3)))
        s.name(s.wire(mc[n], mc[n].left(6)))
    for n in "ABC":
        s.name(s.wire(se["PHASE_" + n], se["PHASE_" + n].left(5)))
    s.name(s.wire(rg["VDDA"], rg["VDDA"].right(3)))
    s.name(s.wire(mc["VDDA"], mc["VDDA"].left(6)))

    a = p.section("how", "How it works", "The microcontroller measures the motor currents and keeps correcting the voltages.")
    a.flow([("Supply", "10 to 28 V"), ("Reverse protection", "one MOSFET"), ("Bulk capacitors", "VM"),
            ("Six MOSFETs", "three half bridges"), ("Motor", "three phases")])
    a.flow([("Shunts", "3 mohm in each phase"), ("Amplifiers", "20 times"), ("Microcontroller", "works out the voltages"),
            ("Gate driver", "switches the MOSFETs")])
    a.note("10 A rms and 20 A peak are design goals\nfor a board without a heatsink.\nNo board has been measured yet.", "Current limit", side="right")
    a.table([("Supply", "Made by", "Used by"),
             ("VM, 10 to 28 V", "supply pads", "power stage, 5 V regulator"),
             ("+5V, 4.99 V", "regulator, from VM", "12 V and 3.3 V regulators, both plugs"),
             ("+12V, 11.9 V", "regulator, from +5V", "gate driver"),
             ("+3V3", "regulator, from +5V", "microcontroller, current amplifiers"),
             ("VDDA", "+3V3 through a filter", "the microcontroller's converters")], side="right")

    s = p.section("holes", "Mounting holes", "M3, not connected to the circuit.")
    for i in range(4):
        s.mark(f"H{i + 1}", (i * 7, 0))
    p.rows(["pages"], ["how"], ["holes"])
