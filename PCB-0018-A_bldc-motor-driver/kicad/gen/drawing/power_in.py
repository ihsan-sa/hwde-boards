"""How the power input sheet is drawn: schem_draw.py runs draw(p). The nets come from the sheet itself."""


def draw(p):
    p.title("Power in", "10 to 28 V arrives here. This page blocks a reversed supply, clips spikes and holds the supply steady.")

    s = p.section("in", "1  Supply pads and reverse protection", "Q101 conducts only when the supply is the right way round.")
    a = s.put("TP101", (0, 0), "left")
    rail = a.start
    q = s.put("Q101", rail.right(36), "left", pin="S", flip=True, text="above")
    s.wire(rail, q["S"])
    s.name(rail.right(3))
    s.power(s.wire(q["D"], q["D"].right(9)))
    u = s.ic("U101", rail.right(20).down(6), left="5 1 - - - 4", right="6 - 3 7 8", bottom="2", w=10, pin="5")
    k = u["5"].left(3)
    s.wire(u["5"], k, k.to_y(rail.y))
    s.wire(u["1"], u["1"].left(3), k)
    c = s.put("C102", u["4"].left(7), "up", text="left")
    s.wire(u["4"], c.start)
    s.wire(c.end, k, route="hv")
    c = s.put("C103", rail.right(8), "down")
    s.wire(u["6"], q["G"], route="hv")
    s.name(u["6"].right(3))
    for n in "378":
        s.nc(u[n])
    b = s.put("TP102", (0, 15), "left")
    s.power(s.wire(b.start, b.start.right(3)))

    s = p.section("how", "2  How the protection works", "A plain diode would do the same job, but it would waste more power.")
    s.note("The right way round: current first flows through the diode inside Q101. U101 wakes up,\n"
           "lifts the gate above the supply and turns Q101 fully on.\n"
           "Reversed: the gate stays low and that diode blocks, so nothing reaches VM.\n"
           "Once on, Q101 conducts both ways. A braking motor can push current back into the supply.")
    s.note("The board has no fuse. The design expects a\n20 A slow fuse in the supply lead.", "Fuse")

    s = p.section("bulk", "3  Spikes and bulk capacitors", "Feed the current pulses of the bridge, so the cable doesn't have to.")
    d = s.put("D101", (0, 0), "down", pin="1")
    b = s.bank((12, 0), ["C101", "C104"], pitch=12)
    s.wire(d.start, b[0].start)
    s.wire(d.end, d.end.down(1), b[0].end.down(1), b[0].end)
    s.power(d.start)
    s.table([("VM", "What happens"), ("up to 28 V", "D101 does nothing"),
             ("45.4 V", "the most D101 lets through, at 33 A"),
             ("50 V", "rating of the ceramic capacitors"), ("60 V", "rating of the MOSFETs"),
             ("63 V", "rating of C101 and C104")], "Voltage limits", side="right")
    s.table([("At 10 A rms in each phase", "Ripple current"),
             ("The bridge asks for 0.5 to 0.6 x 10 A", "5 to 6 A rms"),
             ("C101 and C104 can each take, estimated", "1 to 2 A rms")], "Capacitor current", side="right")
    s.note("The ceramics on the power stage page carry a part.\n"
           "These two may still set the limit for continuous current.")
    p.rows(["in", "how"], ["bulk"])
