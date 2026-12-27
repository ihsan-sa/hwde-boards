"""How the stereo amp schematic is drawn: schem_draw.py runs draw(p). The nets come from the sheet itself."""
import math


def gain_db(khz, ohms):
    """Coil and capacitor filter, one output leg. Each leg drives half of the speaker."""
    x = khz / 61.0
    q = (ohms / 2) / (10e-6 / 680e-9) ** 0.5
    return -10 * math.log10((1 - x * x) ** 2 + (x / q) ** 2)


def channel(p, key, title, side, pos, neg, jack):
    """One output filter. pos and neg are (output net pin, coil, capacitor, snubber resistor, snubber capacitor)."""
    s = p.section(key, title, f"Turns the {side} switching outputs back into music for the speaker.")
    ends = []
    for y, (coil, cap, res, small) in ((0, pos), (11, neg)):
        l = s.put(coil, (0, y), "right", pin="1")
        a = s.put(cap, l.end.right(3), "down")
        b = s.chain(l.end.right(11), [res, small], gap=1)
        s.wire(l.end, a.start, b[0].start)
        ends.append(b[0].start)
        s.label(l.start, "left", stub=4)
    j = s.ic(jack, (ends[0].x + 8, 0), left="1 - - 2", w=4, names=False)
    s.text(j["1"].right(6), "+")
    s.text(j["2"].right(6), "-")
    s.wire(ends[0], j["1"])
    s.wire(ends[1], j["2"], route="hv")
    return s


def draw(p):
    p.title("Stereo class-D amplifier",
            "PCB-0017-A.  Takes line-level stereo and drives two speakers of 4 ohm or more from 12 V.")

    s = p.section("power", "1  12 V in", "Power for the whole board, 10.8 to 13.2 V. Use a supply that can give 4 A.")
    j = s.ic("J1", (0, 0), right="1 - 2", w=5, names=False)
    s.text(j["1"].left(9.5), "+12 V")
    s.text(j["2"].left(9.5), "GND")
    c = s.bank(j["1"].right(4), ["D1", "C13", "C14"])
    s.power(s.wire(j["1"], c[0].start))
    s.put("TP1", (38, 2), "up")
    s.note("D1 clips the spike when a live supply is plugged in.\n"
           "C13 and C14 hold up the 12 V on loud notes.\n"
           "Nothing protects against a reversed supply. Check + and - first.", "Before you connect it")

    s = p.section("decoupling", "6  Capacitors at the amplifier's supply pins",
                  "They sit right at U1 and feed its fast switching.")
    s.bank((0, 0), ["C6", "C7", "C9", "C11", "C8", "C10", "C12"])
    s.note("C6 is for AVCC, the quiet analog supply.\n"
           "C7, C9, C11 are for PVCC pins 18 and 19.\nC8, C10, C12 are for PVCC pins 31 and 32.", side="right")

    s = p.section("input", "2  Line in", "Stereo from a phone, computer or preamp.")
    j = s.ic("J2", (0, 0), right="3 - - - - 1 - - 2", w=5, names=False)
    for pin, word in (("3", "Left"), ("1", "Right"), ("2", "GND")):
        s.text(j[pin].left(9.5), word)
    for pin, ref in (("3", "C1"), ("1", "C3")):
        k = s.put(ref, j[pin].right(3), "right")
        s.wire(j[pin], k.start)
        s.label(k.end)
    for x, ref in ((21, "C2"), (31, "C4")):
        s.label(s.put(ref, (x, 1), "down").start, "left")
    s.note("C1 and C3 block DC. With the 60 k input they pass\n"
           "everything above 1 / (2 pi x 60k x 1 uF) = 2.7 Hz.\n"
           "C2 and C4 ground the unused minus inputs.", "Input capacitors")

    s = p.section("amp", "3  Amplifier", "Two channels. Each one drives both ends of its speaker, 400 kHz switching.")
    u = s.ic("U1", (0, 0),
             left="LINP LINN RINP RINN - - - - SDZ FAULTZ - - MUTE - - - PLIMIT GVDD - - - - - GAIN/SLV - MODSEL AM2 AM1 AM0 - SYNC",
             right="BSPL - - OUTPL - - BSNL - - OUTNL - - BSPR - - OUTPR - - BSNR - - OUTNR",
             top="AVCC PVCC", bottom="GND EP", w=11)
    for n in ("LINP", "LINN", "RINP", "RINN"):
        s.label(u[n], "left")
    for bs, out, ref in (("BSPL", "OUTPL", "C16"), ("BSNL", "OUTNL", "C15"),
                         ("BSPR", "OUTPR", "C18"), ("BSNR", "OUTNR", "C17")):
        k = s.put(ref, u[bs].right(3), "down")
        s.wire(u[bs], k.start)
        s.wire(k.end, k.end.to_y(u[out]), u[out])
        s.label(u[out].right(7))
        s.wire(u[out], u[out].right(7))
    n = u["SDZ"].left(6)
    s.wire(u["SDZ"], n)
    s.wire(u["FAULTZ"], u["FAULTZ"].left(1), u["SDZ"].left(1))
    r = s.put("R2", n.up(1), "up", pin="1")
    s.wire(n, r.start)
    r = s.put("R3", u["MUTE"].left(6), "down", pin="1")
    s.wire(u["MUTE"], r.start)
    s.wire(u["PLIMIT"], u["PLIMIT"].left(1), u["GVDD"].left(1))
    k = s.put("C5", u["GVDD"].left(7), "down")
    s.wire(u["GVDD"], k.start)
    r = s.put("R1", u["GAIN/SLV"].left(6), "down", pin="1")
    s.wire(u["GAIN/SLV"], r.start)
    s.table([("Pin", "Wired", "Result"),
             ("GAIN/SLV", "R1, 5.6 k to ground", "Gain of 20 dB (10 times)"),
             ("AM2, AM1, AM0", "ground", "Switches at 400 kHz"),
             ("MODSEL", "ground", "BD mode"),
             ("PLIMIT", "GVDD", "No power limit"),
             ("SDZ, FAULTZ", "tied, R2 to +12 V", "Restarts by itself after a fault"),
             ("MUTE", "R3 to ground", "Sound on")], "How the chip is set up", side="right")
    s.note("C15 to C18 lift the gate drive\nof the upper switches above 12 V.\n"
           "U1 cools through the pad under\nit, into the board's copper.\n"
           "Steady full power into 4 ohm is too hot:\nU1 shuts down, then restarts by itself.\nMusic is far below that heat.", "Good to know", side="right")

    channel(p, "left", "4  Left speaker", "left", ("L1", "C19", "R4", "C23"), ("L2", "C20", "R5", "C24"), "J3")
    channel(p, "right", "5  Right speaker", "right", ("L3", "C21", "R6", "C25"), ("L4", "C22", "R7", "C26"), "J4")

    a = p.about("How it works")
    a.flow([("Line in", "capacitors block DC"),
            ("Amplifier", "10 times bigger, as 12 V pulses"),
            ("Filter", "smooths the pulses into music"),
            ("Speaker", "driven from both ends")])
    f = list(range(1, 81))
    a.plot([(f, [gain_db(k, 8) for k in f], "8 ohm speaker"),
            (f, [gain_db(k, 4) for k in f], "4 ohm speaker")],
           x="Frequency, kHz", y="Level, dB", title="What the output filter lets through",
           size=(20, 8), side="right", ylim=(-10, 5))
    a.table([("Speaker", "Power each", "Supply current"), ("4 ohm", "15.6 W", "2.9 A"), ("8 ohm", "8.4 W", "1.5 A")],
            "Full power, both channels")
    a.note("Filter corner: 1 / (2 pi x sqrt(10 uH x 680 nF)) = 61 kHz.\n"
           "At 20 kHz, the top of hearing, the level moves by less than 1 dB.\n"
           "R4 to R7 with C23 to C26 damp the high-frequency ringing from the switching.\n"
           "Power is calculated for 12 V and 1 % distortion. The board has not been built or measured.")
    p.rows([("power", "input"), "amp", ("left", "right")], ["decoupling"])
