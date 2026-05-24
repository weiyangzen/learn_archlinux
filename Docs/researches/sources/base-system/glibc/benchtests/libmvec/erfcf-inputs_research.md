# Research: sources/base-system/glibc/benchtests/libmvec/erfcf-inputs

Source group: `group-002237-b185c39850a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/benchtests/libmvec/erf-inputs`

- **Purpose**: Static benchmark input corpus for `double erf` vector math tests in glibc `benchtests/libmvec`.
- **Important config/symbols**:
  - `## args: double`
  - `## ret: double`
  - `## includes: math.h`
  - Comment declares normal-distribution sampling in `(-6, 6)`, mean `0`, stddev `1`.
  - Body is a large list of C-style hexadecimal floating literals.
- **Dependencies**:
  - Immediate header dependency: `math.h`.
  - Implicit dependency on the benchtest input parser/driver format used by glibc.
- **Integration role**:
  - Feeds deterministic, realistic-value inputs into `erf` scalar/vector implementations for throughput/accuracy benchmarking.
  - Enables cross-run reproducibility (no runtime RNG).
- **Risks / caveats**:
  - Dataset quality is only as good as offline generation; distribution drift or accidental edits would bias benchmark representativeness.
  - Tail coverage exists but is sparse versus central mass, so extreme-input behavior may be under-stressed.
- **Study notes**:
  - This file’s structure is data-only and format-driven; correctness depends on preserving metadata lines and literal fidelity.
  - Values are full `double` precision literals, useful for sensitive libm comparisons.

## `sources/base-system/glibc/benchtests/libmvec/erfc-inputs`

- **Purpose**: Companion benchmark corpus for `double erfc`.
- **Important config/symbols**:
  - Same metadata schema as `erf-inputs` (`double` args/ret, `math.h` include).
  - Same style of hex-float literals and same stated Gaussian range/profile.
- **Dependencies**:
  - `math.h` and the same benchtest parser contract.
- **Integration role**:
  - Provides standardized inputs for `erfc` benchmarking, aligning workload shape with `erf`.
- **Risks / caveats**:
  - The corpus appears intentionally mirrored with `erf-inputs`; if one changes without the other, comparability between `erf`/`erfc` benchmark results can degrade.
  - Same representativeness/tail-density concerns as above.
- **Study notes**:
  - Likely designed for apples-to-apples performance comparisons between related special functions under identical input distributions.
  - Any edit should be synchronized with methodology docs or paired datasets.

## `sources/base-system/glibc/benchtests/libmvec/erfcf-inputs`

- **Purpose**: Static benchmark corpus for `float erfcf`.
- **Important config/symbols**:
  - `## args: float`
  - `## ret: float`
  - `## includes: math.h`
  - Comment declares Gaussian sampling in `(-4, 4)`, mean `0`, stddev `1`.
  - Large list of hex float literals with reduced mantissa precision (single-precision).
- **Dependencies**:
  - `math.h` plus benchtest input-format parser.
- **Integration role**:
  - Drives `erfcf` vector/scalar benchmark paths with deterministic single-precision inputs.
  - Separates float workload characteristics from double datasets.
- **Risks / caveats**:
  - Float quantization reduces distinctness of nearby samples; may smooth tiny accuracy/perf differences.
  - If the declared range/distribution no longer matches generation procedure, benchmark interpretation becomes unreliable.
- **Study notes**:
  - Precision truncation is expected and intentional; do not “upgrade” literals to double style.
  - Keep metadata and ordering stable for reproducible longitudinal performance tracking.

