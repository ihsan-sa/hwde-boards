"""How the linear regulator schematic is drawn: schem_draw.py runs draw(p). The nets come from the sheet itself."""


def draw(p):
    p.title("Block basics: 5 V to 3.3 V linear regulator",
            "PCB-0012-A.  Makes 3.3 V, up to 0.5 A, from a 5 V supply.")

    s = p.section("ldo", "1  Power in, regulator, power out", "U1 turns the extra 1.7 V into heat.")
    j = s.ic("J1", (0, 0), right="1 - 2", w=4)
    c = s.put("C1", j["1"].right(6), "down")
    u = s.ic("U1", c.start.right(15), left="VIN", right="2 4", bottom="GND", w=8)
    s.wire(j["1"], c.start, u["VIN"])
    s.power(j["1"].right(3))
    c = s.put("C2", u["2"].right(5), "down")
    s.wire(u["4"], u["4"].right(1), u["2"].right(1))
    k = s.ic("J2", c.start.right(23), left="1 - 2", w=4)
    s.wire(u["2"], c.start, k["1"])
    s.power(k["1"].left(3))
    s.note("Pin 4 is the metal tab. It is the 3.3 V output, not ground.", "The tab")
    s.note("C2 keeps U1 stable. U1 needs some resistance in this\ncapacitor, and C2 has 0.8 ohm.\n"
           "Don't swap it for a ceramic or a polymer one.", "The output capacitor")

    s = p.section("heat", "2  Why the board has so much copper", "The 3.3 V copper around the tab is U1's heatsink.")
    s.plot([([342, 490, 645, 1000, 1089], [125, 119, 116, 115, 115], "")], x="Copper joined to the tab, mm2", y="Chip temperature, C",
           title="U1 at full load in 50 C air", size=(30, 9), ylim=(105, 130), xlim=(300, 1600), points=[(1089, 115, "this board, 1089 mm2")])
    s.note("(5.25 V - 3.3 V) x 0.51 A = 1.0 W\n50 C + 1.0 W x 65 C/W = 115 C\nU1 is rated for 125 C at most.", "Heat at full load", side="right")

    a = p.about("How it works")
    a.flow([("Supply", "4.75 to 5.25 V"), ("U1", "3.3 V"), ("Load", "up to 0.5 A")])
    p.rows(["ldo"], ["heat"])
