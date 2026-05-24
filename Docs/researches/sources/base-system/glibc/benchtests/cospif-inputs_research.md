# Research: sources/base-system/glibc/benchtests/cospif-inputs

Source group: `group-002215-7df7008892a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/benchtests/cosf-inputs`
- **Purpose:** Large randomized `float` input corpus for `cosf` benchmark timing/accuracy behavior.
- **Symbols/config:** `## args: float`, `## ret: float`, `## includes: math.h`, `## name: workload-random`; payload is hex-float literals (positive/negative, mixed magnitudes).
- **Dependencies:** C99 hex-float parsing and benchtests data-loader conventions (`##` metadata + scalar list).
- **Integration role:** Feeds benchtests harness cases for scalar `cosf` performance and branch/argument-reduction stress.
- **Risks/study notes:** No explicit edge markers (NaN/Inf/subnormal labels); behavior coverage depends entirely on sampled distribution.

### `sources/base-system/glibc/benchtests/cosh-inputs`
- **Purpose:** Random `double` workload for `cosh`.
- **Symbols/config:** Metadata plus comment `# Random inputs in [-10.00,10.00]`; hex `double` values.
- **Dependencies:** `math.h`, hex-float literal parsing, benchmark loader.
- **Integration role:** Exercises `cosh` in a bounded real range where growth is significant but far from overflow.
- **Risks/study notes:** Symmetric-function testing can hide sign-handling defects if dataset isn’t balanced enough; no explicit boundary probes.

### `sources/base-system/glibc/benchtests/coshf-inputs`
- **Purpose:** `float` counterpart of `cosh` random workload.
- **Symbols/config:** `args/ret: float`, random range comment `[-10,10]`, `workload-random`.
- **Dependencies:** Same loader/`math.h` path as other bench input files.
- **Integration role:** Measures single-precision `coshf` paths and argument reduction/approximation behavior.
- **Risks/study notes:** Float quantization may cluster effective test points; lacks explicit overflow-threshold cases.

### `sources/base-system/glibc/benchtests/cospi-inputs`
- **Purpose:** Random `double` inputs for `cospi` benchmark corpus.
- **Symbols/config:** `## name: workload-core-math1`; comment says `# random inputs in [-2pi,2pi]`; hex values.
- **Dependencies:** `math.h` and benchtests parser.
- **Integration role:** Tests `cospi` implementation with mixed-sign inputs around multiple periods.
- **Risks/study notes:** `cospi(x)` is period-1 in `x`; documenting range in `pi` units can confuse maintainers if interpreted as raw-angle semantics.

### `sources/base-system/glibc/benchtests/cospif-inputs`
- **Purpose:** Random `float` corpus for `cospif`.
- **Symbols/config:** Range comment `[-4,4]`, `workload-random`, scalar hex-float list.
- **Dependencies:** Same benchtests input format and math function plumbing.
- **Integration role:** Single-precision periodic-function workload; likely stresses near-integer/half-integer behavior.
- **Risks/study notes:** No labeled “hard” points (exact integers, half-integers) despite those being critical for `cospi`-family correctness.

### `sources/base-system/glibc/benchtests/erf-inputs`
- **Purpose:** Random `double` inputs for `erf` in nonnegative domain up to saturation.
- **Symbols/config:** Comment defines `b` as smallest value where `erf(b)` rounds to `1`; range `[0,b]`.
- **Dependencies:** `math.h`, loader metadata.
- **Integration role:** Covers transition from linear region to near-1 saturation for `erf`.
- **Risks/study notes:** Only nonnegative inputs listed; odd-symmetry negatives must be covered elsewhere to validate sign path.

### `sources/base-system/glibc/benchtests/erfc-inputs`
- **Purpose:** Random `double` corpus for `erfc` from `0` to near underflow-to-zero threshold.
- **Symbols/config:** Comment defines `b` as smallest value where `erfc(b)` rounds to `0`; range `[0,b]`.
- **Dependencies:** Standard benchtests data ingestion.
- **Integration role:** Focuses on tail accuracy/underflow region, critical for `erfc`.
- **Risks/study notes:** Tail-heavy behavior is sensitive to tiny perturbations; random-only sets may miss deterministic worst-case cancellation points.

### `sources/base-system/glibc/benchtests/erfcf-inputs`
- **Purpose:** `float` version of `erfc` threshold-focused workload.
- **Symbols/config:** `b=0x1.41bbf6p+3` noted as first input where `erfcf` rounds to `0`; range `[0,b]`.
- **Dependencies:** `float` parsing + benchtests conventions.
- **Integration role:** Exercises single-precision decay tail and rounding-to-zero boundary.
- **Risks/study notes:** Precision loss in float tail may make benchmark very implementation-sensitive; no explicit denormal annotations.

### `sources/base-system/glibc/benchtests/erff-inputs`
- **Purpose:** `float` random inputs for `erff` up to rounding-to-1 threshold.
- **Symbols/config:** Comment defines `b=0x1.f5a888p+1` as smallest value rounding to `1`; range `[0,b]`.
- **Dependencies:** Same metadata/list parser path.
- **Integration role:** Covers core/saturation transition for single-precision `erf`.
- **Risks/study notes:** Nonnegative-only dataset; symmetry and sign-edge coverage rely on other suites.

### `sources/base-system/glibc/benchtests/exp-inputs`
- **Purpose:** Composite benchmark corpus for `exp` including random workload and targeted hard/slow paths.
- **Symbols/config:** 
  - Mixed unnamed literals near `1`, near overflow (`~0x1.6200315...p9`), and tiny perturbations (`p±256` terms).
  - Named subsets: `## name: 144bits`, `## name: 768bits`, `## name: workload-random.wrf`.
  - Comments reference slow paths in `sysdeps/ieee754/dbl-64/mpexp.c`.
- **Dependencies:** Bench harness must support multiple named blocks and very wide dynamic range values.
- **Integration role:** Validates both fast path and multiprecision fallback behavior, plus broad random `[-10,10]` runtime profile.
- **Risks/study notes:** High maintenance complexity; subtle literal edits can silently drop coverage of multiprecision-triggering regions.

### `sources/base-system/glibc/benchtests/exp10-inputs`
- **Purpose:** Random `double` workload for `exp10`, spanning underflow-edge to overflow-edge domain.
- **Symbols/config:** Range comment provides `a` (smallest nonzero-rounding input) and `b` (smallest `+Inf` rounding input); inputs sampled in `[a,b]`.
- **Dependencies:** `math.h`, parser, and robust handling of extreme-magnitude arguments.
- **Integration role:** Stress-tests base-10 exponential across full practical dynamic range, emphasizing boundary transitions.
- **Risks/study notes:** Very wide domain may dilute mid-range density; boundary correctness is highly sensitive to constant selection and rounding mode assumptions.

