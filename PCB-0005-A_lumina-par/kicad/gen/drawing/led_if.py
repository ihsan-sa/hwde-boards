"""LED connector page of the LUMINA colour light board, drawn by schem_draw.py."""


def draw(p):
    p.title("LED connector", "The LEDs and their temperature sensor sit on their own metal plate, on a cable from J5.")

    s = p.section("conn", "1  Cable to the LEDs", "Each colour has its own plus wire and its own ground wire.")
    j = s.ic("J5", (0, 0), right="1 - - - - - 3 - - - - - 5 - - - - - 7 - - - - - 10", left="2 4 6 8 9 - 11 12", w=13,
             says={"1": "red +", "3": "green +", "5": "blue +", "7": "white +", "10": "sensor",
                   "2": "ground", "4": "ground", "6": "ground", "8": "ground", "9": "ground", "11": "tab", "12": "tab"})
    a = j["2"].left(2)
    s.wire(j["2"], a, a.to_y(j["9"]), j["9"])
    for n in "468":
        s.wire(j[n], a.to_y(j[n]))
    s.power(s.wire(a.to_y(j["9"]), a.left(2.5).to_y(j["9"])), side="left")
    for n, d in (("1", "D501"), ("3", "D502"), ("5", "D503"), ("7", "D504")):
        k = j[n].right(10)
        s.wire(j[n], k)
        s.put(d, k, "down", kind="zener", anode="2")
        s.label(s.wire(k, k.right(3)), "right")
    s.label(s.wire(j["10"], j["10"].right(13)), "right")
    s.note("D501 to D504 stop a pulse from the cable at about 15 V.", side="below")

    s = p.section("leds", "What is on the cable", "Not on this board.")
    s.table([("Pins", "What is on the cable", "Voltage"),
             ("1, 2", "Red LEDs", "4.8 V at most"),
             ("3, 4", "Green LEDs", "6.8 V at most"),
             ("5, 6", "Blue LEDs", "6.8 V at most"),
             ("7, 8", "White LEDs", "6.8 V at most"),
             ("9, 10", "Temperature sensor, 10k at 25 C", "")])
    s.note("Each colour is two LEDs in series, twice in parallel.\nHighest LED voltages from the datasheet:\nred 2 x 2.4 V = 4.8 V, the others 2 x 3.4 V = 6.8 V.", title="LED voltage")

    s = p.section("tp", "2  Pads for a temperature probe", "Bare copper on ground.")
    for x, r in ((0, "TP501"), (16, "TP502")):
        q = s.put(r, (x, 0), "up")
        s.power(q.start)
    s.note("Tape a thermocouple here to measure how hot\nthe board gets while the LEDs run.\n\nUse a meter that isn't connected to earth. This ground\nfloats, and an earthed probe can stop the power.")
    p.rows(["conn", ("leds", "tp")])
