# Research: sources/base-system/glibc/benchtests/libmvec/powrf-inputs

Source group: `group-002251-c497f8e24548`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/benchtests/libmvec/powrf-inputs`

- **Purpose**: Pre-generated benchmark input corpus for a 2-argument float power routine in libmvec benchtests (`powrf`: `float,float -> float`), focused on throughput/perf behavior rather than hand-picked correctness corner cases.
- **Important symbols/configuration**:
  - `## args: float:float`
  - `## ret: float`
  - `## includes: math.h`
  - Distribution note: arg1 sampled in `(0, 1e+02)`, arg2 in `(-10, 10)`, normal-like generation with means `0/0`, stddev `16/8`, then range-limited.
  - Data format is hex float pairs: `base, exponent`.
- **Dependencies**:
  - `math.h` for pow/powf declarations in generated/consuming benchmark C.
  - Bench input parser in the libmvec benchmark generation path (metadata-driven).
- **Integration role**:
  - Acts as workload trace consumed by benchmark codegen/runtime to feed consistent inputs across runs/architectures.
  - Positive-only bases avoid invalid real-domain cases for fractional exponents, keeping the benchmark mostly in defined real arithmetic.
- **Risks / caveats**:
  - Distribution-heavy dataset may under-represent adversarial/ULP-sensitive edge cases (subnormals, NaN/Inf, signed zero patterns).
  - Large `base^exponent` combinations can overflow/underflow; benchmark may measure exceptional-path cost, not only “typical” powf path.
  - Reproducibility metadata (seed/generator version) is not embedded in the file.
- **Study notes**:
  - For accuracy-focused study, pair with targeted edge-case vectors; this file is primarily workload realism.
  - If comparing SIMD variants, verify identical row ordering/consumption semantics to avoid benchmark skew.

## FILE: `sources/base-system/glibc/benchtests/libmvec/rsqrt-inputs`

- **Purpose**: Pre-generated benchmark corpus for reciprocal square root on doubles (`rsqrt`: `double -> double`) in libmvec benchtests.
- **Important symbols/configuration**:
  - `## args: double`
  - `## ret: double`
  - `## includes: math.h`
  - Distribution note: positive inputs in `(0, 1.8e+308)`, nominal mean `1`, stddev `50`.
  - Data format is one hex float per line.
- **Dependencies**:
  - `math.h` for sqrt/related declarations in benchmark harness.
  - Same metadata-based libmvec bench input loading pipeline.
- **Integration role**:
  - Provides a fixed, architecture-neutral workload for rsqrt microbenchmarks, enabling stable perf comparisons.
  - Positive domain avoids invalid `sqrt(x)` domain cases and keeps focus on finite real-number execution paths.
- **Risks / caveats**:
  - Although declared max range reaches near `DBL_MAX`, visible samples are mostly moderate magnitudes; very-extreme exponent stress may be sparse.
  - Limited explicit coverage of denormals/NaN/Inf/zero-edge behavior unless incidentally present.
  - As with other generated traces, lack of embedded generator seed/process metadata can hinder exact regeneration audits.
- **Study notes**:
  - Good for throughput and branch-path profiling.
  - For numerical robustness analysis, supplement with crafted vectors near `0`, subnormal thresholds, and overflow-adjacent magnitudes.

