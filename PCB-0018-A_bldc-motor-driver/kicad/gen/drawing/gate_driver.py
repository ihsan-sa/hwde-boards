"""How the gate driver sheet is drawn: schem_draw.py runs draw(p). The nets come from the sheet itself."""


def draw(p):
    p.title("Gate driver", "One chip turns six logic signals from the microcontroller into gate drive for the six MOSFETs.")

    s = p.section("ctl", "1  Commands from the microcontroller", "INHx turns on the upper MOSFET of a phase, INLx the lower one.")
    u = s.ic("U301", (0, 0), left="INHA INLA INHB INLB INHC INLC", right="DT - - - - - MODE", w=10)
    for n in "INHA INLA INHB INLB INHC INLC".split():
        s.label(u[n], "left")
    for n, r, x in (("DT", "R301", 10), ("MODE", "R302", 5)):
        r = s.put(r, u[n].right(x), "down")
        s.wire(u[n], r.start)
        s.name(u[n].right(1))
    s.table([("Part", "What it sets"), ("R301", "about 200 ns with both MOSFETs off at each change-over"),
             ("R302", "a high INLx turns the lower MOSFET on")])
    s.note("Both MOSFETs of a phase on at once would short the supply.\nThe 200 ns gap prevents that.", "Why the gap")

    s = p.section("gates", "2  Gate lines", "To the three half bridges on the next page.")
    u = s.ic("U301", (0, 0), right="BSTA - - - - SHA GHA GLA - - BSTB - - - - SHB GHB GLB - - BSTC - - - - SHC GHC GLC", w=8)
    for x, c in (("A", "C301"), ("B", "C302"), ("C", "C303")):
        c = s.put(c, u["BST" + x].right(6), "down")
        s.wire(u["BST" + x], c.start)
        s.name(u["BST" + x].right(1))
        s.wire(c.end, c.end.to_y(u["SH" + x].y))
        s.wire(u["SH" + x], u["SH" + x].right(10))
        s.label(u["SH" + x].right(10))
        for g in ("GH", "GL"):
            s.label(s.wire(u[g + x], u[g + x].right(10)))

    s = p.section("sup", "3  Supply", "12 V for the gates.")
    u = s.ic("U301", (16, 0), left="GVDD", bottom="6 7 8 25", w=12, pin="GVDD")
    b = s.bank((0, 0), ["C304", "C305"])
    s.power(b[0].start)
    s.wire(b[1].start, u["GVDD"])

    s = p.section("boot", "4  How the upper gates get their voltage", "An upper gate has to sit above the motor supply.")
    s.flow([("Lower MOSFET on", "PHASE_x is at ground"), ("C301 to C303 charge", "from +12V, to about 11 V"),
            ("Upper MOSFET on", "PHASE_x rises to VM"), ("The capacitor rises too", "gate sits 11 V above VM")])
    s.note("12 V minus about 0.8 V in the chip's diode = about 11 V. One turn-on takes about 52 nC:\n"
           "52 nC / 1 uF = 0.05 V lost.\n"
           "The capacitor charges only while the lower MOSFET is on. An upper MOSFET can't stay on for ever.")
    p.rows(["ctl", "gates", "sup"], ["boot"])
