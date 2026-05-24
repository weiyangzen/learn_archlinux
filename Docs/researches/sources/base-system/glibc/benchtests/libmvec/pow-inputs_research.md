# Research: sources/base-system/glibc/benchtests/libmvec/pow-inputs

Source group: `group-002248-ec276fe3f881`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/benchtests/libmvec/pow-inputs`

- **Purpose**
  - Data corpus for `pow` benchmarking in `libmvec` benchtests.
  - Provides pre-generated input pairs for a `double pow(double, double)` workload.

- **Important symbols/configuration**
  - `## args: double:double` → two `double` inputs per test case.
  - `## ret: double` → expected operation result type is `double`.
  - `## includes: math.h` → benchmark source using this data expects `<math.h>`.
  - Commented distribution spec:
    - `arg1` range: `(0, 2.6e+02)`
    - `arg2` range: `(-1.3e+02, 1.3e+02)`
    - means `0;0`, stddev `32;16`
  - Body format: comma-separated hex floating literals (`0x...p±n`) per line.

- **Dependencies**
  - Directly tied to C floating-point parsing and `pow` from `<math.h>`.
  - Uses hex-float literals, so tooling/parsers must preserve exact lexical values.

- **Integration role**
  - Acts as deterministic benchmark input for the `pow` path in `benchtests/libmvec`.
  - Metadata header likely consumed by the bench harness to bind argument/return types and required includes.

- **Risks / caveats**
  - Very large positive/negative exponents and tiny/large bases can trigger overflow/underflow/subnormal behavior, which can dominate timing.
  - Dataset appears mostly positive-base (consistent with avoiding NaN from non-integer exponents on negative bases), so branch/domain coverage may be biased.
  - File is very large; accidental reformatting can break parser expectations or reproducibility.

- **Study notes**
  - Treat as generated benchmark fixture, not hand-edited logic.
  - For analysis, sample by exponent/base magnitude buckets to understand stress regions.
  - If extending, keep the same metadata/header conventions and hex-float style for reproducible parsing.

