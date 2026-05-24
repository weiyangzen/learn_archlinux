# Research: sources/base-system/glibc/benchtests/sincos-inputs

Source group: `group-002224-280a70ac9b2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/benchtests/sin-inputs`

- **Purpose**: Input corpus for `sin(double)` benchtests; provides deterministic values across tiny, moderate, huge, and near-limit magnitudes to measure performance and stability of argument reduction paths.
- **Important symbols/configuration**:
  - `## includes: math.h`
  - `## args: double`
  - `## ret: double`
  - Named workload blocks:
    - `## name: workload-random.wrf` with random values in `[-10, 10]`
    - `## name: workload-huge.wrf` with values in largest binary64 binade `[2^1023, 2^1024)`
  - Mixed literal styles: C hex-float (`0x...p...`) and high-precision decimal constants.
- **Dependencies**: Consumed by glibc `benchtests` data-driven harness/generator (the metadata header format is the contract), and indirectly by libm `sin` implementations under test.
- **Integration role**: Acts as shared benchmark stimulus for `sin`, including workload subsets that isolate common-case trig calls (`[-10,10]`) versus worst-case argument reduction (huge exponents and near-overflow-scale inputs).
- **Risks / gotchas**:
  - Any edit that changes ordering, literal spelling, or section markers can break reproducibility/comparability.
  - Huge-magnitude inputs are essential for stress coverage; trimming them biases results toward fast-path behavior.
  - Decimal + hex mix can produce subtle parse/rounding differences if toolchains or generators change.
- **Study notes**:
  - Treat this as a curated distribution, not random noise.
  - For analysis, segment by magnitude classes (`small`, `medium`, `huge`, `near-1 ulp-perturbed`) before comparing timings.

## `sources/base-system/glibc/benchtests/sincos-inputs`

- **Purpose**: Input corpus for `sincos(double, double*, double*)` benchtests; validates joint sine/cosine path performance and behavior with the same hard inputs used by standalone trig tests.
- **Important symbols/configuration**:
  - `## includes: math.h`
  - `## args: double:<double *>:<double *>` (input angle plus output pointers)
  - Seed values near typical angles (`0.9`, `2.3`, `3.7`, etc.), then:
    - `# Taken from sin-inputs` (large shared block)
    - `# Taken from cos-inputs` (large shared block)
    - `## name: 768bits` high-precision decimal and near-1 hex-float values
- **Dependencies**: Same bench harness metadata parser; relies on compatibility with sin/cos input formats since it imports those datasets inline.
- **Integration role**: Bridges standalone `sin`/`cos` stress corpora into the combined `sincos` benchmark so argument-reduction and output-write costs are measured together under identical difficult inputs.
- **Risks / gotchas**:
  - Cross-file synchronization risk: if `sin-inputs`/`cos-inputs` evolve, this copied dataset can drift.
  - Pointer-output signature means harness correctness is critical (output storage effects can influence microbench behavior).
  - The `768bits` block likely targets precision-sensitive boundaries; accidental normalization/rewrapping of literals can alter intent.
- **Study notes**:
  - Compare `sincos` vs separate `sin+cos` runs using the same magnitude buckets to isolate shared argument-reduction benefits.
  - Keep provenance comments (`Taken from ...`) intact; they are important for traceability and future corpus refreshes.

