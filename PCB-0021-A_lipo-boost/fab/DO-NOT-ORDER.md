# Do not order from this folder (checked 2026-12-25)

The gerber zip is older than the board: the top copper differs from a fresh export of the current board.
The other gerber layers and the drills match.

The export also reports a failing verify gate and stale drc_routed and dfm gates.
Pass the gates, export the whole package again, then delete this file.
