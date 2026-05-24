# Research: sources/base-system/glibc/benchtests/libmvec/powr-inputs

Source group: `group-002250-1e68d4b50540`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/benchtests/libmvec/powr-inputs`

**Purpose**
- Input dataset for benchmarking `powr` in glibc `libmvec` benchtests.
- Contains only argument pairs (no expected outputs), so it is performance-focused rather than correctness-oracle data.

**Important Symbols / Configuration**
- Metadata header:
  - `## args: double:double` (two `double` inputs)
  - `## ret: double` (single `double` output)
  - `## includes: math.h`
- Distribution note states normally distributed random inputs with approximate ranges:
  - arg1 in `(0, 2.6e+02)`
  - arg2 in `(-1.3e+02, 1.3e+02)`
  - means `0;0`, stddev `32;16`
- Body format: one test case per line, two hex floating literals separated by comma.

**Dependencies**
- Depends on benchtest input parser conventions for `##` directives.
- Uses C99 hex-float literals, so consumers must parse via compliant `strtod`/compiler/runtime paths.
- `math.h` include requirement is declared for the generated/compiled benchmark harness.

**Integration Role**
- Feeds the `powr` benchmark path in `benchtests/libmvec`, likely to exercise vectorized math implementation throughput across mixed magnitudes/exponents.
- Static corpus enables repeatable cross-run performance comparisons.

**Risks / Gaps**
- arg1 appears strictly positive, so invalid-domain negative-base behavior is not covered.
- Wide exponent ranges can trigger overflow/underflow/Inf/0/subnormal results, which may skew timing toward exceptional paths.
- Commented statistical ranges are descriptive, not enforced schema; consumers should not assume hard bounds.
- No provenance fields (seed/version/tool) for generation process beyond inline comment.

**Study Notes**
- Treat this as a benchmark workload definition, not a numerical-accuracy truth set.
- If validating behavior, pair with scalar reference checks and classify special-result frequency (Inf/NaN/underflow) to interpret timing fairly.
- Hex literals preserve exact bit patterns; keep this format when regenerating/transforming data to avoid accidental drift.

