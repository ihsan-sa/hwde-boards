# Do not order from this folder (checked 2026-12-27)

The gerbers match the board. Three things still block the order:

- The verify gate fails with 35 findings: `reports/gate-verify.json`. `../../PCB-0007-0015-TRIAGE-2026-12-27.md` says which are real faults.
- EPC2019 (LCSC C2836675, Q201 and Q202) was out of stock at LCSC on 2026-08-09. The stock hasn't been checked since.
- C201's part (LCSC C60474) had none to sell on 2026-12-27. Five boards need 5.

Pass the gate, find stock, export the whole package again, then delete this file.
