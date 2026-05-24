# Research: sources/base-system/glibc/benchtests/log10p1f-inputs

Source group: `group-002220-074d378ffbd3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/benchtests/log10p1f-inputs`
- **Purpose:** Float input corpus for `log10p1f` bench testing, tagged `workload-spec2017.wrf`.
- **Important symbols/config:** `## args: float`, `## ret: float`, `## includes: math.h`, one named workload block, hex-float literals for exact bit patterns.
- **Dependencies:** glibc benchtests input parser and `<math.h>` function prototype resolution.
- **Integration role:** Provides realistic, skewed production-style values (many near `1.0`, many large exponents) for perf/behavior measurement.
- **Risks:** Very workload-specific; sparse explicit edge classes (NaN/Inf/`x≈-1`) for a `p1` function; may under-cover worst-domain boundaries.
- **Study notes:** This dataset appears reused across other float log-family files, so cross-benchmark comparisons can be correlated.

### `sources/base-system/glibc/benchtests/log1p-inputs`
- **Purpose:** Double corpus for `log1p`, generated as random `x*2^e`.
- **Important symbols/config:** Comment documents `x in [1/2,1]`, `e in [-53,1024]`; exact hex-double constants.
- **Dependencies:** Bench harness + `<math.h>`.
- **Integration role:** Stresses huge dynamic range from tiny to massive positive arguments.
- **Risks:** Mostly positive/non-near-`-1` inputs; weaker coverage for cancellation-critical `x≈0` micro-regime and domain-error paths.
- **Study notes:** Good for throughput and range robustness; not sufficient alone for tight-ULP edge validation near special points.

### `sources/base-system/glibc/benchtests/log1pf-inputs`
- **Purpose:** Float corpus for `log1pf`, tagged `workload-random`.
- **Important symbols/config:** `x*2^e` with `e in [-29,127]`; hex-float constants; float-specific distribution.
- **Dependencies:** Bench harness + `<math.h>`.
- **Integration role:** Exercises single-precision implementation across most normal/subnormal-adjacent scales.
- **Risks:** Limited explicit boundary/special-value cases; mostly random positives.
- **Study notes:** Useful complement to trace-based `spec2017` sets; still needs targeted hand-picked pathological cases.

### `sources/base-system/glibc/benchtests/log2-inputs`
- **Purpose:** Double corpus for `log2`.
- **Important symbols/config:** Exact hex-double literals with very large positive/negative exponents.
- **Dependencies:** Bench harness + `<math.h>`.
- **Integration role:** Stresses exponent extraction/reduction paths over extremely wide magnitudes.
- **Risks:** Domain seems mostly positive, so exceptional branches may be underrepresented.
- **Study notes:** Strong for scale coverage and denormal/normal transition behavior.

### `sources/base-system/glibc/benchtests/log2f-inputs`
- **Purpose:** Float corpus for `log2f`, tagged `workload-spec2017.wrf`.
- **Important symbols/config:** Same metadata style (`args/ret/includes/name`) and large hex-float list.
- **Dependencies:** Bench harness + `<math.h>`.
- **Integration role:** Realistic trace-driven perf input for float base-2 log.
- **Risks:** Reused trace may bias optimization toward this one workload pattern.
- **Study notes:** Appears effectively the same stream as `logf`/`log2p1f`/`log10p1f` inputs.

### `sources/base-system/glibc/benchtests/log2l-inputs`
- **Purpose:** Long-double corpus for `log2l`.
- **Important symbols/config:** `## args: long double`, literals with `l` suffix; comment says random values in `[-exp(1), exp(1)]`.
- **Dependencies:** Bench harness + `<math.h>`.
- **Integration role:** Tests long-double path with both valid positives and invalid non-positive values.
- **Risks:** Includes many negative inputs (domain errors), so timing can mix normal computation with exception/NaN handling.
- **Study notes:** Split valid/invalid subsets when interpreting performance or correctness regressions.

### `sources/base-system/glibc/benchtests/log2p1-inputs`
- **Purpose:** Double corpus for `log2p1` (`log2(1+x)`), tagged `workload-core-math1`.
- **Important symbols/config:** Comment states random `x in (-1,10)`; many hex-double values including negatives close to `-1`.
- **Dependencies:** Bench harness + `<math.h>`.
- **Integration role:** Targets valid `p1` domain including hard near-`-1` region and moderate positives.
- **Risks:** If near-`-1` density is low, worst-condition numerics can still be under-sampled.
- **Study notes:** Better domain shaping for `p1` than reused `spec2017` float lists.

### `sources/base-system/glibc/benchtests/log2p1f-inputs`
- **Purpose:** Float corpus for `log2p1f`, tagged `workload-spec2017.wrf`.
- **Important symbols/config:** Large hex-float stream; standard bench metadata header.
- **Dependencies:** Bench harness + `<math.h>`.
- **Integration role:** Provides stable, repeatable float workload for base-2-plus-one log bench.
- **Risks:** Inputs are largely positive and trace-driven, not explicitly focused on `x→-1` danger zone for `p1`.
- **Study notes:** High overlap with other `spec2017.wrf` float input files suggests shared workload lineage.

### `sources/base-system/glibc/benchtests/logb-inputs`
- **Purpose:** Minimal directed tests for `logb` exponent extraction behavior.
- **Important symbols/config:** Two named groups: `subnormal` (`min/max` subnormal doubles) and `normal` (`1.0`, `1024.0`).
- **Dependencies:** Bench harness + `<math.h>`.
- **Integration role:** Sanity/perf spot-check for canonical exponent-class transitions.
- **Risks:** Very small sample size; no NaN/Inf/zero-sign edge matrix beyond minimal points.
- **Study notes:** Good smoke coverage, not representative throughput coverage.

### `sources/base-system/glibc/benchtests/logbf-inputs`
- **Purpose:** Directed tests for `logbf` with subnormal and normal float magnitudes.
- **Important symbols/config:** Uses float hex constants (`0x1p-149`, `0x1.fffff8p-128`) plus normals.
- **Dependencies:** Bench harness + `<math.h>`.
- **Integration role:** Verifies exponent handling around float subnormal boundaries.
- **Risks:** Header says `## args: double`/`## ret: double` despite float-oriented values and filename; potential metadata inconsistency to verify in harness conventions.
- **Study notes:** Confirm whether bench parser coerces types by filename/function target rather than header.

### `sources/base-system/glibc/benchtests/logf-inputs`
- **Purpose:** Float corpus for `logf`, tagged `workload-spec2017.wrf`.
- **Important symbols/config:** Same hex-float trace style and metadata block as other `spec2017` float logs.
- **Dependencies:** Bench harness + `<math.h>`.
- **Integration role:** Main production-like float log benchmark stream.
- **Risks:** Correlated with multiple other benchmarks due to likely identical input list.
- **Study notes:** Useful for apples-to-apples implementation diffs, less useful for broad functional edge coverage.

### `sources/base-system/glibc/benchtests/lrint-inputs`
- **Purpose:** Directed rounding-to-integer inputs for `lrint` behavior and branch-path timing.
- **Important symbols/config:** Includes signed zeros, tiny fractions, half cases (`±0.5`, `±123.5`), large magnitudes up to `1e200`.
- **Dependencies:** Bench harness + `<math.h>`, plus active FP rounding mode/exception environment.
- **Integration role:** Exercises tie handling, sign handling, normal rounding, and overflow-range behavior.
- **Risks:** Out-of-range values for `long` (e.g., `1e200`) can raise `FE_INVALID`/implementation-defined results; timing may reflect exception handling.
- **Study notes:** Interpret results alongside current rounding mode and exception-mask settings.

### `sources/base-system/glibc/benchtests/lrintf-inputs`
- **Purpose:** Float variant of directed `lrintf` inputs.
- **Important symbols/config:** Same structure as double file with `f` suffix literals; includes extreme values like `1e15f`, `-1e30f`.
- **Dependencies:** Bench harness + `<math.h>`, FP environment.
- **Integration role:** Covers float-specific rounding and overflow behavior.
- **Risks:** Several values are out of integer range; exception-path costs can dominate.
- **Study notes:** Pair analysis with `lrint-inputs` to separate precision effects from control-path effects.

