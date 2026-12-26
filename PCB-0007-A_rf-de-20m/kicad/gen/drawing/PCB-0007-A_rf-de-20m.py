"""Cover page of the 20 MHz power amplifier's schematic, drawn by schem_draw.py."""


def draw(p):
    p.title("20 MHz Class E power amplifier",
            "PCB-0007-A.  Turns 25 to 36 V DC into about 77 to 170 W of 20 MHz power for a 50 ohm load.")

    s = p.section("pages", "Pages", "Click a box to open its page. A name on a wire is the same wire on every page.")
    s.sheet("hk", (0, 0), "5 V supply", "Power input, and a small buck\nthat makes 5 V for the gate driver.\nJoined by its supply symbols only", w=18)
    a = s.sheet("stage", (24, 0), "Switching stage", "Drive input, gate driver,\ntwo GaN transistors and\nthe supply choke", right="SW", w=17)
    b = s.sheet("tank", (48, 0), "Output network", "Two coils and two capacitor banks\nthat turn the pulses into a sine,\nand the output connector", left="SW", w=18)
    s.wire(a["SW"], b["SW"])
    s.name(a["SW"].right(2))

    s = p.section("how", "How it works", "Power goes left to right. The two transistors work in parallel as one switch, 20 million times a second.")
    s.flow([("Input J101", "25 to 36 V DC"), ("Choke L201 + L202", "0.94 uH"), ("Switch Q201 + Q202", "20 MHz, 45 % on"),
            ("Series L301 + C_s", "passes 20 MHz only"), ("Match L302 + C_m", "fits the 50 ohm load"), ("Output J301", "50 ohm")])
    s.note("In Class E the network is tuned so the voltage across the switch has\n"
           "fallen to almost zero by itself when the switch turns on. The energy\n"
           "in the switch's own capacitance is then not wasted as heat.", "Why Class E", side="right")
    s.table([("Supply", "Made by", "Used by"), ("+40V", "Bench supply at J101. Run it at 25 to 36 V", "Choke L201, buck U101"),
             ("+5V", "Buck U101", "FB201"), ("+5V_DRV", "+5V through bead FB201", "Gate driver U201"),
             ("GND", "J101", "Everything")])

    s = p.section("sim", "What to expect", "Simulated with the parts fitted here, not measured.")
    v = [25, 30, 36, 40]
    s.plot([(v, [76.7, 113.8, 168.5, 211.4], "Output, W"), (v, [98.2, 122.2, 152.1, 172.5], "Switch peak, V")],
           x="Supply voltage at J101, V", y="W or V", title="Output power and switch voltage", size=(22, 11), ylim=(50, 250))
    s.note("Don't run it at 40 V with these parts: the switch would see 172 V,\n"
           "over this board's own limit of 155 V. The transistors are rated 200 V.\n"
           "There is no fuse and no protection on the board. Set a current limit\n"
           "on the bench supply, and always connect a 50 ohm load rated for the power.", "Limits", side="right")
    p.rows(["pages"], ["how"], ["sim"])
