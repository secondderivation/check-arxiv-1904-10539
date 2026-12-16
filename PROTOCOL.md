# Review protocol for 1904.10539v1

Public edition of the original decision rules, including any pre-run amendment. The original fingerprints, revisions and dates are in [SOURCES.json](SOURCES.json). The numbered checks describe the initial analysis. They do not define the later sensitivity tests or the scope of the offline replay. S0 means a reporting detail, S1 a local discrepancy. V5 denotes the critique.

See [the numerical conventions](conventions.json).

## Original decision rules

~~~text
Approximate values: 5 % rule for c200; dex offsets round to the printed two decimals with the stated sign; collapse ordering by the O(100 t0) rule with 30 t0 / 300 t0 band reported; evaporation statement consistent if p(sigma/m = 10) lies in [0.5, 2]; Maxwellian factor to 1e-6. Mismatch: S0 (reading/rounding), unless the collapse ordering reverses under every reading, which is an S1 review flag for V5.
~~~

## Current scope

Analytic field timescales for two halo concentrations. See [evidence and limitations](EVIDENCE.md) for subsequent checks. The packaged script verifies selected arithmetic on saved inputs only.
