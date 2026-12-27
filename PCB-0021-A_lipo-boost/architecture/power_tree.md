# Power tree - PCB-0021-A

| Rail | Source | Range | Budget | Notes |
|---|---|---|---|---|
| VBUS | J1 | 4.5-5.5 V | 1.34 A typical, 1.25 to 1.43 A (R2) | raw, before U1 |
| +SYS | U1 OUT | 4.4 V (USB) / VBAT (no USB) | boost Iin up to ~1.9 A (3.0 V cell) + 0.49 A charge | U1 dissipates up to 1.3 W (5.0 V in, 3.4 V cell, a small load on the output); 1.6 W at 5.25 V in |
| VBAT | J2 | 3.0-4.2 V | charge 0.49 A typical, 0.44 to 0.55 A (R3) / discharge ~2 A | cell assumed protected |
| +5V | U2 | 5.00 V typ | 1.0 A rated, ~1.3 A margin | ~0.45 W total loss |
LEDs 1-2 mA each from +SYS. Under full load plugged in, boost takes ~1.24 A of the 1.34 A limit, so about 0.1 A is left for the cell. The cell takes up to 0.55 A, which is 1C at 550 mAh: a smaller cell needs a higher R3 (PROVISIONAL). R4 stops a charge after 6.7 h at the least, 9.1 h typically: enough for about 2.5 Ah. Reconciles research/power.md; no budget changed.
