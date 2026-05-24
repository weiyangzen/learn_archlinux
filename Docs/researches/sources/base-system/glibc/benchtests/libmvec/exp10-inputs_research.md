# Research: sources/base-system/glibc/benchtests/libmvec/exp10-inputs

Source group: `group-002238-1b558900d46b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/benchtests/libmvec/erff-inputs`

- **Purpose:** Static benchmark input corpus for `erff` (float error function) in glibc `libmvec` benchtests.
- **Important symbols/config:**
  - `## args: float`
  - `## ret: float`
  - `## includes: math.h`
  - Comment states distribution: normal, range `(-4, 4)`, mean `0`, stddev `1`.
  - Values are C hex-float literals (single-precision-oriented dataset).
- **Dependencies:** Consumed by glibc benchtest data-loader format plus `math.h`-declared function signatures.
- **Integration role:** Drives repeatable, distribution-shaped performance/behavior evaluation of vector/scalar `erff` implementations, especially around typical central-domain inputs.
- **Risks:**
  - Dataset is mostly “natural” Gaussian inputs; weak for worst-case/corner validation.
  - Any literal corruption or parser mismatch breaks determinism.
  - Limited explicit stress of NaN/Inf/subnormal/extreme boundary semantics.
- **Study notes:** Good for throughput profiling on common magnitudes; pair with adversarial/edge datasets for numerical robustness review.

---

### `sources/base-system/glibc/benchtests/libmvec/exp-inputs`

- **Purpose:** Static benchmark input corpus for `exp` (double exponential) in `libmvec` benchtests.
- **Important symbols/config:**
  - `## args: double`
  - `## ret: double`
  - `## includes: math.h`
  - Commented distribution: normal, range about `(-7.1e+02, 7.1e+02)`, mean `0`, stddev `16`.
  - C hex-float literals (double precision).
- **Dependencies:** Same bench input-file parser conventions + `math.h` prototypes + exp benchmark harness.
- **Integration role:** Exercises performance/accuracy across broad dynamic range, including values near practical overflow/underflow transition territory for `exp`.
- **Risks:**
  - Near-threshold values can produce `Inf`/subnormal/0 depending on implementation and rounding path; benchmark interpretation must account for that.
  - Gaussian-heavy sampling may under-cover specially crafted cancellation/argument-reduction corner cases.
  - Format drift (headers/literals) can silently skew benchmark comparability across runs.
- **Study notes:** This file is distribution-realistic and range-aware; useful to cross-check with explicit boundary vectors around `ln(DBL_MAX)` and denormal cutoffs.

---

### `sources/base-system/glibc/benchtests/libmvec/exp10-inputs`

- **Purpose:** Static benchmark input corpus for `exp10` (base-10 exponential) in `libmvec` benchtests.
- **Important symbols/config:**
  - `## args: double`
  - `## ret: double`
  - `## includes: math.h`
  - Commented distribution: normal, range about `(-3.1e+02, 3.1e+02)`, mean `0`, stddev `16`.
  - Hex-float double literals; same file schema as other bench datasets.
- **Dependencies:** glibc bench input parser + `math.h` function declarations + exp10 benchmark target.
- **Integration role:** Provides deterministic workload aligned with `exp10` numeric limits (range close to base-10 overflow boundary), enabling stable vector math benchmarking.
- **Risks:**
  - Values near ±range edge can trigger overflow/underflow behavior changes, affecting comparability if exception handling differs.
  - Statistical corpus favors central normal samples over pathological argument patterns.
  - Manual edits are high-risk due to very long literal list and strict parser expectations.
- **Study notes:** Strong for repeatable perf runs and range-appropriate sampling; complement with targeted boundary tests around `log10(DBL_MAX)`/`log10(DBL_MIN)` equivalents.

