"""Supply page of the USB buck board, drawn by schem_draw.py."""


def draw(p):
    p.title("3.3 V supply", "One switching converter makes 3.3 V from the 5 V of the USB port.")

    s = p.section("buck", "1  Buck converter", "AP63203: fixed 3.3 V out, up to 2 A, switches at 1.1 MHz.")
    u = s.ic("U2", (0, 0), left="VIN - EN", right="BST - SW - FB", bottom="GND", w=8)
    c = s.bank(u["VIN"].left(19), ["C1", "C2"])
    s.power(c[0].start)
    s.wire(c[1].start, u["VIN"])
    s.wire(u["EN"], u["EN"].left(2), u["EN"].left(2).to_y(u["VIN"].y))
    b = s.put("C3", s.wire(u["BST"], u["BST"].right(3)), "right")
    sw = s.wire(u["SW"], u["SW"].right(8))
    s.wire(b.end, b.end.to_x(sw.x - 1), sw.left(1))
    s.name(u["SW"].right(1))
    coil = s.put("L1", sw, "right")
    o = s.bank(coil.end.right(4), ["C4", "C5"])
    s.wire(coil.end, o[0].start)
    s.power(o[1].start)
    s.wire(u["FB"], coil.end.right(1).to_y(u["FB"].y), coil.end.right(1))

    s = p.section("why", "2  Why these values")
    s.note("4.7 uH is the nearest standard size to the 3.9 uH the datasheet\n"
           "lists. Ripple in the coil at 5.0 V in:\n"
           "3.3 x (1 - 3.3 / 5.0) / (4.7 uH x 1.1 MHz) = 0.22 A peak to peak", "Coil L1")
    s.note("10 uF is the datasheet's value, and also the most the USB rules\n"
           "let a device put on the 5 V wire. Don't add more here.", "Input capacitor C1")
    s.note("C3 lifts the gate drive of the chip's upper switch.\n"
           "FB goes straight to 3.3 V: this version has its divider inside.\n"
           "EN is tied to 5 V, so the supply starts as soon as USB is plugged in.", "The rest")
    v = [4.4 + 0.05 * i for i in range(18)]
    s.plot([(v, [1000 * 3.3 * (1 - 3.3 / x) / (4.7 * 1.1) for x in v], "")], x="Voltage from USB, V", y="Coil ripple, mA",
           title="Coil ripple over the USB voltage range", size=(20, 8), side="right", ylim=(150, 250))
    p.rows(["buck"], ["why"])
