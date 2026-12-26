# PCB-0024-A lumina-flash: hand assembly notes

**LED turn-on peak (2026-12-25): accepted for the first prototype.** In simulation the LED current reaches up to about 19.5 A for about 13 us at turn-on (both channels together, cable 1 uH or less). The LED is rated 18 A continuous and 27 A surge below 10 % duty and 10 ms. This was agent ac80e's engineering call; the owner said it is not their decision and did not review the numbers. **Conditions:** measure the LED cable at 1 uH or less (`J3-HARNESS.md`), and check both shunts with a scope before the LEDs are connected for good.

## Q20, Q21 (IRFP260N, TO-247) on the heatsink
- The tab is the drain: Q20 tab = LED_K1, Q21 tab = LED_K2. The two tabs must not touch each other, the heatsink, or GND.
- Mount each with a TO-247 insulating pad (silicone or Kapton, rated for 100 V or more) and an insulating shoulder washer on the M3 screw.
- Before first power: measure each tab to the heatsink and tab to tab; both must read more than 1 MOhm. A short here puts the full bank across the LEDs with no current control.

## First power
- First power with a dummy load and a current-limited bank supply, scope on the shunt sense (R20, R21) to check that the current loop is stable before the LEDs are fitted. The loop is only simulated (`reports/led-loop-2026-12-25/README.md`). Repeat the check with the real LED cable at its full length: a dummy load on short wires hides the problem. With the LEDs fitted, start at low brightness and look at the turn-on current peak.
