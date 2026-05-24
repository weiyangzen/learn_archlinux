# Research: sources/base-system/glibc/benchtests/libmvec/exp10m1f-inputs

Source group: `group-002239-88721924ad88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/benchtests/libmvec/exp10f-inputs`

**Purpose**
- Input corpus for `libmvec` benchmark of `exp10f` (`float -> float`), using C99 hex-float literals.
- Designed as randomized normal-distribution workload: stated range `(-37, 38)`, mean `0`, stddev `8`.

**Important symbols / configuration**
- Metadata header:
  - `## args: float`
  - `## ret: float`
  - `## includes: math.h`
- Values are precomputed constants (not generated at runtime), so benchmark runs are deterministic.

**Dependencies**
- Relies on math declarations from `math.h` and benchmark harness parsing this file format.
- No code logic here; this is pure data consumed by benchtest machinery.

**Integration role**
- Feeds realistic mixed-sign magnitudes to vectorized base-10 exponent implementation.
- Range sits near float overflow boundary for `10^x` on upper tail, so it exercises fast paths plus extreme handling.

**Risks / caveats**
- Distribution is broad but not targeted for corner-case density (few near-zero cancellation probes, few exact boundaries).
- Positive tail near +38 can trigger overflow sensitivity depending on implementation details and rounding.
- As static random data, statistical representativeness is fixed and may miss regressions in narrow domains.

**Study notes**
- Hex-float encoding preserves exact binary inputs and avoids decimal parse ambiguity.
- Good file to compare throughput/latency behavior against `exp10m1f` with identical input shape.

---

## `sources/base-system/glibc/benchtests/libmvec/exp10m1-inputs`

**Purpose**
- Input corpus for `exp10m1` benchmark (`double -> double`), i.e., compute `10^x - 1`.
- Stated distribution: range about `(-3.1e+02, 3.1e+02)`, mean `0`, stddev `16`.

**Important symbols / configuration**
- Metadata header:
  - `## args: double`
  - `## ret: double`
  - `## includes: math.h`
- Uses high-precision hex-float literals (double-precision mantissas).

**Dependencies**
- Consumed by glibc benchtest/libmvec harness; requires `math.h` prototype visibility.
- Data-only file; behavior comes from benchmark driver and libm implementation.

**Integration role**
- Stresses `exp10m1` over a very wide dynamic range, including near-overflow territory for base-10 exponent in double.
- Useful for checking vector math behavior under large positive/negative arguments and mixed workloads.

**Risks / caveats**
- Large positive inputs near ~`+310` can overflow (`+inf`) for `10^x - 1`; large negative inputs approach `-1`.
- Random-normal mix may under-represent tiny `|x|` where `exp10m1` has its most numerically delicate cancellation regime.
- Benchmark conclusions can be skewed toward extreme-range handling rather than small-argument accuracy/perf.

**Study notes**
- Compared with float files, this set is clearly widened and precision-upgraded for double testing.
- Good candidate for pairing with a dedicated “near-zero dense” dataset if validating `exp10m1` kernel quality.

---

## `sources/base-system/glibc/benchtests/libmvec/exp10m1f-inputs`

**Purpose**
- Input corpus for `exp10m1f` benchmark (`float -> float`) in `libmvec`.
- Header states same normal-distribution profile as `exp10f`: range `(-37, 38)`, mean `0`, stddev `8`.

**Important symbols / configuration**
- Metadata header:
  - `## args: float`
  - `## ret: float`
  - `## includes: math.h`
- Hex-float constants; deterministic benchmark stream.

**Dependencies**
- Same benchtest data-path dependency pattern as other files (`math.h` + harness parser).

**Integration role**
- Exercises vectorized `10^x - 1` for float under broad, mostly non-small inputs.
- Enables apples-to-apples performance comparison with `exp10f` on the same argument distribution.

**Risks / caveats**
- This dataset appears value-for-value aligned with `exp10f-inputs` at float precision; that helps comparability but may limit function-specific stress.
- For `exp10m1f`, small-`x` cancellation-sensitive region is likely sparse in this random-normal spread.
- Upper-tail inputs near float overflow threshold may dominate exceptional-path behavior.

**Study notes**
- Likely intentional reuse of float stream for cross-function benchmarking consistency.
- For deeper numeric validation of `exp10m1f`, add targeted micro-input sets around `x≈0` and around overflow cutoffs.

