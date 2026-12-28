# Do not order from this folder (checked 2026-12-27)

The gerbers match the board. Two things still block the order:

- The verify gate fails with 10 findings: `reports/gate-verify.json`. `../../PCB-0007-0015-TRIAGE-2026-12-27.md` says which are real faults.
- U3 (SHT40, LCSC C2909890) had none to sell at JLC on 2026-12-27. Five boards need 5. Mouser had 63038. JLC can also order it in through Global Sourcing, 1-3 days of review and 9-20 days of purchasing.

Stock for the hand-soldered headers J3 and J4 wasn't checked.

Pass the gate, find stock, export the whole package again, then delete this file.
