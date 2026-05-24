# Research: sources/base-system/glibc/benchtests/floorf-inputs

Source group: `group-002217-61e05dd2210e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/benchtests/expl-inputs`
- Purpose: input corpus for benchmarking `expl` (`long double -> long double`) on many random values.
- Important symbols/config: `## args: long double`, `## ret: long double`, `## includes: math.h`; values are hex FP literals with `l` suffix, mostly in `[-10, 10]`.
- Dependencies: `math.h`; parser must support C hex long-double literals.
- Integration role: data-only workload consumed by glibc bench harness for timing/throughput comparisons.
- Risks/study notes: broad random coverage but little explicit edge targeting (overflow/underflow, `NaN`, `Inf`, denormals).

## `sources/base-system/glibc/benchtests/expm1-inputs`
- Purpose: benchmark dataset for `expm1` (`double -> double`) with emphasis on extreme numeric range.
- Important symbols/config: range comment defines `a` near “rounds to -1” boundary and `b` near overflow-to-`+Inf` boundary; metadata uses `math.h`.
- Dependencies: `math.h`; robust handling of hex double literals.
- Integration role: exercises accuracy/perf where `expm1` is sensitive (near cancellation and near overflow).
- Risks/study notes: mostly random points inside range; limited explicit structured edge cases (`NaN`, signed zero behavior not explicitly listed).

## `sources/base-system/glibc/benchtests/expm1f-inputs`
- Purpose: random workload for `expm1f` (`float -> float`) across float-relevant stability/overflow limits.
- Important symbols/config: `## name: workload-random`; stated range `[-14.495465, 88.722832]`; hex float literals.
- Dependencies: `math.h`.
- Integration role: float-path counterpart to `expm1-inputs`, useful for SIMD/scalar float benchmarking.
- Risks/study notes: comment text says “`expm1`” once where `expm1f` is expected; likely harmless but documentation inconsistency.

## `sources/base-system/glibc/benchtests/ffs-inputs`
- Purpose: benchmark inputs for `ffs(int)` returning first-set-bit index.
- Important symbols/config: `## args: int`, `## ret: int`, `## includes: strings.h`; includes mixed odd/even, powers of two, and `0`.
- Dependencies: `strings.h`.
- Integration role: integer bit-op benchmark dataset for libc bit-scan path.
- Risks/study notes: mostly positive literals; signed-negative `int` behavior coverage is limited.

## `sources/base-system/glibc/benchtests/ffsll-inputs`
- Purpose: benchmark inputs for `ffsll(long long)` returning first-set-bit index.
- Important symbols/config: `## args: long long`, `## ret: int`, diverse 64-bit hex literals plus small constants.
- Dependencies: declared `string.h` (not `strings.h`), which may be intentional in this tree but is worth verifying.
- Integration role: 64-bit bit-scan benchmark corpus.
- Risks/study notes: no obvious `0` case present; include-header choice may be portability-sensitive.

## `sources/base-system/glibc/benchtests/floor-inputs`
- Purpose: compact functional/perf probe set for `floor(double)`.
- Important symbols/config: includes signed zero, sub-unit magnitudes, near-integer values, and very large magnitudes (`1e200`).
- Dependencies: `math.h`.
- Integration role: small deterministic smoke-style benchmark set.
- Risks/study notes: very small corpus; no explicit `NaN`/`Inf` inputs.

## `sources/base-system/glibc/benchtests/floorf-inputs`
- Purpose: float counterpart for `floorf(float)`.
- Important symbols/config: same pattern as double file with `f` literals and large magnitudes (`1e15f`, `-1e30f`).
- Dependencies: `math.h`.
- Integration role: quick float-path benchmark sanity set.
- Risks/study notes: tiny sample size; no explicit special IEEE values.

## `sources/base-system/glibc/benchtests/fma-inputs`
- Purpose: large random workload for `fma(double,double,double)`.
- Important symbols/config: `## args: double:double:double`, `## name: workload-0_10`; comment says inputs in `[0,10]`; comma-separated triples.
- Dependencies: `math.h`.
- Integration role: stresses fused multiply-add throughput/latency under dense real-world-like random data.
- Risks/study notes: strong volumetric coverage but narrow domain (non-negative, bounded); comment has minor typo (“in in”).

## `sources/base-system/glibc/benchtests/fmaf-inputs`
- Purpose: float workload for `fmaf(float,float,float)`, parallel to `fma-inputs`.
- Important symbols/config: `## name: workload-0_10`; mostly `f` suffixed hex float triples.
- Dependencies: `math.h`.
- Integration role: float/SIMD FMA performance corpus.
- Risks/study notes: similar domain narrowness (`[0,10]`); occasional literal formatting inconsistency can matter if parser is strict.

## `sources/base-system/glibc/benchtests/fmal-inputs`
- Purpose: long-double workload for `fmal(long double,long double,long double)`.
- Important symbols/config: triples of hex long-double literals with `l` suffix; heavy sign/magnitude variation.
- Dependencies: `math.h`.
- Integration role: high-precision FMA benchmark path (x87/soft-fp/arch-specific long-double implementations).
- Risks/study notes: very large file without explicit named sub-workloads or documented generation bounds; harder to audit reproducibility.

## `sources/base-system/glibc/benchtests/fmax-inputs`
- Purpose: semantic benchmark/validation set for `fmax(double,double)`.
- Important symbols/config: sections include finite/sign combos, infinities, `## name: qNaN`, and `## name: sNaN`.
- Dependencies: `math.h`; uses compiler builtins (`__builtin_inf`, `__builtin_nan`, `__builtin_nans`).
- Integration role: validates IEEE-754 edge behavior while also providing benchmark inputs.
- Risks/study notes: compact but targeted; good for correctness semantics, not throughput diversity.

## `sources/base-system/glibc/benchtests/fmaxf-inputs`
- Purpose: float variant for `fmaxf(float,float)`.
- Important symbols/config: mirrors double file with `__builtin_inff`, `__builtin_nanf`, `__builtin_nansf`; named NaN sections.
- Dependencies: `math.h`.
- Integration role: float-specific IEEE behavior and benchmark parity with `fmax`.
- Risks/study notes: one literal appears as `-78.5` (no `f`) in a float file; likely implicit conversion, but inconsistent style.

## `sources/base-system/glibc/benchtests/fmin-inputs`
- Purpose: semantic benchmark/validation set for `fmin(double,double)`.
- Important symbols/config: same structured case groups as `fmax` (finite, infinities, qNaN, sNaN).
- Dependencies: `math.h` and NaN/Inf builtins.
- Integration role: edge-case correctness coverage for min-selection semantics.
- Risks/study notes: targeted set, not distribution-heavy workload.

## `sources/base-system/glibc/benchtests/fminf-inputs`
- Purpose: float variant for `fminf(float,float)`.
- Important symbols/config: mirrors `fmin-inputs` with float builtins and named NaN subsections.
- Dependencies: `math.h`.
- Integration role: ensures float min semantics are benchmarked consistently with double variant.
- Risks/study notes: same float-literal inconsistency (`-78.5` without `f`) appears; should be checked for style/parser strictness.

