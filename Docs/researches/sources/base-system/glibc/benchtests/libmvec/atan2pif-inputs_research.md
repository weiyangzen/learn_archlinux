# Research: sources/base-system/glibc/benchtests/libmvec/atan2pif-inputs

Source group: `group-002233-259ea0346b61`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/benchtests/libmvec/atan2f-inputs`

- **Purpose**: Static input corpus for benchmarking `atan2f`-related libmvec paths with float pairs.
- **Important symbols/configuration**:
  - `## args: float:float`
  - `## ret: float`
  - `## includes: math.h`
  - Generator note says normally distributed random inputs with means `0;0`, stddev `4;4`, with float-domain range bounds.
- **Dependencies**: C hex-float parsing and the benchtests input reader format (metadata header + comma-separated values).
- **Integration role**: Feeds repeatable benchmark runs for vector/scalar math implementations; gives mixed signs and varied magnitude ratios.
- **Risks / gaps**:
  - No explicit `NaN`, `Inf`, `+0/-0` cases visible in this file.
  - Random corpus can leave axis-near-zero and exact-boundary behavior under-covered unless other files cover them.
- **Study notes**:
  - Good for quadrant-mix and ratio-driven path behavior.
  - Worth pairing with dedicated special-case datasets when validating full `atan2f` semantics.

### `sources/base-system/glibc/benchtests/libmvec/atan2pi-inputs`

- **Purpose**: Double-precision workload for `atan2pi` benchmarking with very wide exponent scaling.
- **Important symbols/configuration**:
  - `## args: double:double`
  - `## ret: double`
  - `## includes: math.h`
  - Generator note: `y*2^f, x*2^e`, with base mantissas in `[1/2,1]` and exponents in `[-1073,1024]`.
- **Dependencies**: Same benchtests parser format and `math.h` context.
- **Integration role**: Stresses dynamic-range handling (including near-subnormal and very large normal magnitudes), useful for performance and numeric stability paths tied to exponent differences.
- **Risks / gaps**:
  - Inputs appear positive-only from the generation rule, so quadrant/sign branches of `atan2` are not covered here.
  - No explicit `NaN/Inf/zero` edge vectors in this file.
- **Study notes**:
  - Excellent for scale/ratio stress.
  - Should be complemented by signed and edge-case corpora to validate full `atan2pi` behavior.

### `sources/base-system/glibc/benchtests/libmvec/atan2pif-inputs`

- **Purpose**: Float workload for `atan2pif`, focused on bounded “typical” random inputs.
- **Important symbols/configuration**:
  - `## args: float:float`
  - `## ret: float`
  - `## includes: math.h`
  - `## name: workload-random`
  - Generator note: random `x,y` in `[-10,10]`.
- **Dependencies**: Bench input parser + C hex-float literal support.
- **Integration role**: Represents mid-range practical input distribution for throughput benchmarking of `atan2pif`.
- **Risks / gaps**:
  - Bounded range excludes extreme exponents/subnormals.
  - Random sampling may not sufficiently hit axis-adjacent or exact-cancellation patterns.
- **Study notes**:
  - Useful “realistic-range” complement to the wide-range `atan2pi-inputs`.
  - For robustness studies, combine with extreme-value and special-value datasets.

