## `sources/base-system/glibc/benchtests/libmvec/acoshf-inputs`

- **Purpose**: Input corpus for benchmarking `acoshf` vector math paths in `libmvec`.
- **Important symbols/config**:
  - `## args: float`
  - `## ret: float`
  - `## includes: math.h`
  - Commented distribution: normally distributed, constrained to `(1, 3.4e+38)`, mean `1`, stddev `4`.
- **Data characteristics**:
  - Hex float literals only.
  - Domain-valid for `acoshf` (`x >= 1`), with many values close to `1` and many very large magnitudes (`p+...`) to stress both near-threshold and asymptotic branches.
- **Dependencies**: C math declarations from `math.h`; benchmark harness/parser that reads this file format.
- **Integration role**: Acts as a deterministic workload file for libmvec bench runs.
- **Risks**:
  - No explicit NaN/Inf/subnormal corner-case coverage is visible.
  - Dataset is heavily random-distribution driven; targeted pathological cases may be underrepresented.
  - If parser assumptions on hex-float formatting change, this file is brittle.
- **Study notes**:
  - Verify how bench harness batches these values into vector widths.
  - Check whether separate files exist for exception-heavy cases (`NaN`, `Inf`, invalid-domain inputs).

## `sources/base-system/glibc/benchtests/libmvec/acospi-inputs`

- **Purpose**: Input corpus for benchmarking double-precision `acospi` behavior (`acos(x)/pi` style API in libmvec context).
- **Important symbols/config**:
  - `## args: double`
  - `## ret: double`
  - `## includes: math.h`
- **Data characteristics**:
  - Signed hex double literals across `[-1, 1]`.
  - Many values near `±1` and many tiny-magnitude values (very negative exponents), useful for branch/precision transitions.
- **Dependencies**: `math.h` plus bench input loader/parser for this metadata-and-literals format.
- **Integration role**: Provides deterministic scalar input stream for vectorized acospi benchmark timing.
- **Risks**:
  - No explicit workload labels; only one implicit stream.
  - No embedded expected outputs, so this is performance-input focused rather than self-validating.
  - Boundary-adjacent values are present, but explicit exact `-1`, `0`, `1` markers are not obvious.
- **Study notes**:
  - Confirm whether accuracy validation is done elsewhere or only timing here.
  - Compare with `acospif-inputs` to understand float vs double coverage strategy.

## `sources/base-system/glibc/benchtests/libmvec/acospif-inputs`

- **Purpose**: Input corpus for benchmarking single-precision `acospif`.
- **Important symbols/config**:
  - `## args: float`
  - `## ret: float`
  - `## includes: math.h`
  - Comment: `# Random inputs in [-1,1]`
  - Workload tag: `## name: workload-random`
- **Data characteristics**:
  - Signed hex float literals in the valid domain.
  - Broad random spread with many near-boundary samples and small-magnitude points.
- **Dependencies**: `math.h`; benchmark harness support for named workload sections.
- **Integration role**: Named random workload used by bench driver for float `acospif` performance runs.
- **Risks**:
  - Single workload label suggests limited scenario diversity unless other files add targeted sets.
  - Random-only generation may miss crafted precision-stress points.
- **Study notes**:
  - Track how `## name` maps to benchmark reporting buckets.
  - Check whether additional named workloads exist (e.g., boundary-focused, denormal-focused).

## `sources/base-system/glibc/benchtests/libmvec/asin-inputs`

- **Purpose**: Input corpus for benchmarking double-precision `asin`.
- **Important symbols/config**:
  - `## args: double`
  - `## ret: double`
  - `## includes: math.h`
  - Commented generation: normal distribution in `(-1, 1)`, mean `0`, stddev `1`.
- **Data characteristics**:
  - Hex double literals with strong concentration around central values but still many near-domain edges.
  - Suitable for measuring typical-case throughput plus some boundary behavior.
- **Dependencies**: `math.h`; shared bench input parser conventions.
- **Integration role**: Deterministic benchmark data source for libmvec `asin` timing runs.
- **Risks**:
  - Distribution-based set may bias toward non-extreme values depending on truncation behavior.
  - No explicit exception/invalid-domain test vectors in this file.
- **Study notes**:
  - Compare distribution shape against `acospi`/`acospif` files (which appear more uniformly random in-domain).
  - Verify whether separate special-value suites are used for correctness/ULP testing outside this benchmark corpus.
