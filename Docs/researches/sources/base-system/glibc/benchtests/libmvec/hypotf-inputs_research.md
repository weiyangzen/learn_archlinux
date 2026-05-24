# Research: sources/base-system/glibc/benchtests/libmvec/hypotf-inputs

Source group: `group-002243-b6761934d4c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/benchtests/libmvec/hypotf-inputs`

**Purpose**
- Static input corpus for benchmarking `hypotf` (single-precision) in glibc `libmvec`.
- Feeds 2-argument float calls (`x`, `y`) and measures float return behavior/performance.

**Important format/config**
- Header directives:
  - `## args: float:float`
  - `## ret: float`
  - `## includes: math.h`
- Body: comma-separated hex float literals (`arg1, arg2`), one test case per line.
- Comment says values are normally distributed with mean `0,0`, stddev `10,10`, nominal range `(-3.4e+38, 3.4e+38)`.

**Dependencies**
- Depends on C hex-float parsing and `math.h` declaration context.
- Consumed by glibc benchtest input-loader conventions (metadata header + raw tuples).

**Integration role**
- Acts as deterministic benchmark data for vector/scalar `hypotf` paths in `libmvec`.
- Supports throughput/comparison runs without generating random inputs at runtime.

**Risks / gaps**
- Distribution appears centered around moderate magnitudes; limited true extremal float-range stress.
- Likely under-covers explicit special cases (`NaN`, `Inf`, signed zero, subnormals).
- `hypotf` overflow-avoidance/scaling logic may be less stressed than with crafted boundary vectors.

**Study notes**
- `hypotf` is sign-insensitive (`sqrt(x*x + y*y)`), so sign variation mostly affects branchless-path realism, not domain.
- Hex exponent (`p±N`) is the fastest way to estimate magnitude when scanning this file.

---

## `sources/base-system/glibc/benchtests/libmvec/log-inputs`

**Purpose**
- Static benchmark input corpus for `log` (double-precision) in glibc `libmvec`.
- Exercises 1-argument double calls with positive-domain values.

**Important format/config**
- Header directives:
  - `## args: double`
  - `## ret: double`
  - `## includes: math.h`
- Body: one hex double literal per line.
- Comment: normal distribution, mean `1`, stddev `50`, range `(0, 1.8e+308)`.

**Dependencies**
- C hex-double literal parsing and `math.h` context.
- Benchtest harness expects this metadata+value-file structure.

**Integration role**
- Provides deterministic, reusable inputs for `log` microbenchmarks in scalar/vectorized math benchmarking.
- Avoids domain faults by using strictly positive values.

**Risks / gaps**
- Exponents span very large magnitudes (including near max finite double), but near-zero/subnormal coverage appears limited.
- Excluding zero/negative values means domain-error/exception paths are not benchmarked.
- Broad random distribution may underrepresent numerically sensitive regions (e.g., dense sampling around `x≈1` for cancellation-sensitive kernels).

**Study notes**
- For `log`, input-region composition strongly impacts measured path mix (table/range-reduction behavior).
- Presence of huge exponents is useful for stressing normalization/range handling, but not sufficient for correctness-edge coverage alone.

