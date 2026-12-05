# loop-sandbox

Throwaway repo for live acceptance checks of the Daily Build Loop (harness-lab, P0). Not a product.

Checks: `python3 -m unittest discover -s tests -t . -v` (stdlib only, no install).
Acceptance tests live in `tests/acceptance/` and are locked by `.loop/locked-tests.txt`.
