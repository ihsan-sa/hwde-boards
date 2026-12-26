# J3 harness note (LED power + NTC, Molex Mini-Fit Jr 2x5)

J3 is a Molex Mini-Fit Jr 39-30-1100 (2x5, vertical PCB header, LCSC C504987). The board-side
rating holds only if the mating harness meets every condition below. Basis: Molex PS-5556-001
4.3 Table 3 and 4.4, drawing note 10 of 39-30-1100, decision D9 in architecture/decisions.md.

Pin map: 1-4 BANK, 5 /NTC_E, 6-7 LED_K1, 8-9 LED_K2, 10 GND.

## Conditions

1. Wire: 16 or 18 AWG stranded copper on pins 1-4 and 6-9. Not 20 AWG.
   - 16/18 AWG: 7 A per circuit (brass, 7-10 circuits). BANK 4 x 7 = 28 A >= 25.5 A (1.5 x 17 A).
     Each LED return 2 x 7 = 14 A >= 12.75 A.
   - 20 AWG gives 5 A per circuit: 4 x 5 = 20 A < 25.5 A. Fails.
2. Terminals: brass Mini-Fit Jr female crimp terminals (5556 series, brass).
   - Phosphor bronze gives 6 A at 16/18 AWG: 4 x 6 = 24 A < 25.5 A. Fails.
3. Equal crimps and equal lengths. Drawing note 10 says the terminals are not designed for
   current sharing, so the 4-pin BANK pole and each 2-pin LED pole share current only if every
   wire in the pole has the same gauge, the same length (cut together) and a crimp made with
   the same tool and die. Crimp with the Molex-specified tool for the terminal; pull-test per
   PS-5556-001 (16 AWG >= 68.4 N, 18 AWG >= 88.0 N).
4. Temperature: brass terminals are rated -40 to +80 C including the 30 K rise at rated current
   (PS-5556-001 4.4). Board air is 60 C (D12). The load is a pulse of at most 25 ms at about
   1.3 A rms per BANK circuit, so the terminal rise stays far under 30 K and the contact stays
   under 80 C. Do not use this harness for a continuous load near the 7 A rating at 60 C air.

5. Inductance: pair each LED return with its BANK wires and keep the cable short. **The loop (both wires
   together) must be 1 uH or less. Measure it with an LCR meter.** The simulation keeps at least 56 degrees of
   phase margin up to 3 uH with a MOSFET of minimum or typical gain (`reports/led-loop-2026-12-25/README.md`),
   but a second review found that a MOSFET with more gain or gate capacitance loses its margin from 1.5 uH
   (`reports/review-board-p11-retune.md`, N2). This is simulation; the real cable has not been measured.

Pin 5 and pin 10 (NTC loop) carry signal current only; any gauge from the same family is fine,
but keep them in the same housing so that pulling the plug opens the NTC loop (D9).
