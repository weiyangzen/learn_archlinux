# Research: sources/base-system/glibc/benchtests/libmvec/log10p1f-inputs

Source group: `group-002245-16afe89aee96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/benchtests/libmvec/log10p1f-inputs`
- **Purpose:** Static float input corpus for benchmarking `log10p1f`-style behavior (log base-10 of `1+x`) in glibc `libmvec` benchtests.
- **Important symbols/configuration:** Metadata header defines `## args: float`, `## ret: float`, `## includes: math.h`; comment states normally distributed random inputs in `(-1, 3.4e+38)`, mean `0`, stddev `50`.
- **Dependencies:** Relies on benchtests data-file parser conventions (header + one hex-float per line) and math prototypes from `math.h`.
- **Integration role:** Acts as deterministic test vectors for repeatable performance/accuracy runs of vector/scalar math paths.
- **Risks:** No explicit NaN/Inf/subnormal/signed-zero edge vectors; distribution heavily favors large positive values, so near-`-1` and near-zero cancellation regimes may be underrepresented relative to true worst-case accuracy testing.
- **Study notes:** Hex-float literals preserve exact bit patterns for float reproducibility; negative samples are present but remain above `-1`, matching real-domain requirements for `log10(1+x)`.

## `sources/base-system/glibc/benchtests/libmvec/log1p-inputs`
- **Purpose:** Double-precision input corpus for `log1p` benchmark coverage in `libmvec`.
- **Important symbols/configuration:** `## args: double`, `## ret: double`, `## includes: math.h`; range comment is `(-1, 1.8e+308)` with the same normal-distribution parameters.
- **Dependencies:** Same benchtests input format dependency; consumed by double-precision benchmark codepaths.
- **Integration role:** Provides fixed, high-precision inputs for deterministic throughput/latency comparisons and stable regression baselines.
- **Risks:** Similar edge-gap risk as float corpus: limited explicit special values and targeted boundary cases; random-normal generation can miss crafted adversarial inputs.
- **Study notes:** Values align with the float corpus structure but include full double mantissa precision, useful for separating algorithmic error from float-rounding effects.

## `sources/base-system/glibc/benchtests/libmvec/log1pf-inputs`
- **Purpose:** Float-precision benchmark inputs for `log1pf` in `libmvec`.
- **Important symbols/configuration:** `## args: float`, `## ret: float`, `## includes: math.h`; same distribution/range note as other float corpus: `(-1, 3.4e+38)`, mean `0`, stddev `50`.
- **Dependencies:** Same parser/format contract and `math.h` function declarations.
- **Integration role:** Supplies deterministic float vectors for repeatable `log1pf` benchmarking and comparison against other math kernels.
- **Risks:** Same representativeness limitations (few explicit pathological IEEE-754 cases, potential undercoverage of `x≈-1` and tiny `x` stress points).
- **Study notes:** In the provided content, this list appears to mirror the `log10p1f-inputs` numeric corpus, suggesting intentional cross-function comparability with identical input distribution.

