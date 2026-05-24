# Research: sources/base-system/glibc/benchtests/nearbyintf-inputs

Source group: `group-002221-bf9167fb2e54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/benchtests/modf-inputs`
- **Purpose:** Input dataset for `modf(double, double*)` benchtests, covering fractional-return behavior and integer-part out-param writes across magnitude bands.
- **Important symbols/config:** Metadata headers (`args: double:<double *>`, `ret: double`, `includes: math.h`) plus named workloads:
  - `workload-0_1`: dense random values in `[-1, 1]` (comment says `[0,1]`, but file includes negatives).
  - `workload-1_maxint`: random values from about `1` to `4.5e15` (near exact-integer boundary region for double).
  - `workload-maxint_maxfloat`: very large finite doubles up to near max exponent (`p+1023`).
  - `workload-integral`: values intended to be integral-path inputs.
- **Dependencies:** `math.h` function signature context; consumed by glibc bench input parser/generator.
- **Integration role:** Drives performance/path coverage for `modf` by separating “small fractional”, “large finite”, and “integral-like” domains.
- **Risks/gaps:** No explicit `NaN`/`Inf` cases; comment/range mismatch in `workload-0_1`; massive static list is hard to audit/regenerate.
- **Study notes:** Good for analyzing sign handling, fractional extraction at huge exponents, and integer-fast-path behavior (`frac == 0` expectations).

### `sources/base-system/glibc/benchtests/modff-inputs`
- **Purpose:** Float-version dataset for `modff(float, float*)` benchmark coverage.
- **Important symbols/config:** Metadata (`args: float:<float *>`, `ret: float`, `includes: math.h`) and workloads:
  - `workload-0`: random `[-1,1]`-scale values.
  - `workload-1`: random `[1, 2^23]`-scale region (critical for float integer-representability boundary).
  - `workload-2`: large finite values up to near `FLT_MAX`.
  - `workload-integral`: integer-oriented inputs.
- **Dependencies:** `math.h`; same bench input infrastructure as double variant.
- **Integration role:** Mirrors `modf-inputs` structure for single precision, enabling precision-specific path/perf comparison.
- **Risks/gaps:** No explicit non-finite inputs; large random corpus can hide accidental distribution bias; comments should be treated as intent, not strict validator.
- **Study notes:** Especially useful for studying behavior near `2^23`, where float mantissa limits change fractional representability.

### `sources/base-system/glibc/benchtests/nearbyint-inputs`
- **Purpose:** Small directed test/bench input list for `nearbyint(double)`.
- **Important symbols/config:** `args: double`, `ret: double`, `includes: math.h`; hand-picked literals include:
  - `±0.0`, tiny values, `±0.5`, near-integers (`0.999`, `1.001`), medium/large magnitudes (`1e15`, `-1e30`, `1e200`).
- **Dependencies:** `math.h`; nearbyint semantics depend on current floating-point rounding mode.
- **Integration role:** Sanity/coverage set for common rounding boundaries and scale extremes.
- **Risks/gaps:** No workload grouping, no non-finite values, and no explicit rounding-mode matrix in the file itself.
- **Study notes:** Tie values (`±0.5`, `±123.5`) are key for mode-sensitive interpretation; include `-0.0` to observe sign-preservation behavior.

### `sources/base-system/glibc/benchtests/nearbyintf-inputs`
- **Purpose:** Float counterpart for `nearbyintf(float)` with directed edge cases.
- **Important symbols/config:** `args: float`, `ret: float`, `includes: math.h`; includes `f`-suffixed analogs of zero, tie, near-integer, and large-magnitude values.
- **Dependencies:** `math.h`; rounding-mode-sensitive behavior as with double version.
- **Integration role:** Quick boundary/scale probe for single-precision rounding behavior.
- **Risks/gaps:** Same as double file: no explicit non-finite coverage, limited sample size, no in-file mode annotation.
- **Study notes:** Compare with `nearbyint-inputs` to isolate precision effects vs rounding-mode effects.

