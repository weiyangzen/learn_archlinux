# Research: sources/base-system/glibc/benchtests/libmvec/acospif-inputs

Source group: `group-002229-e7bfd6545d60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/glibc/benchtests/libmvec/acoshf-inputs`

- **Purpose**
  - Float input corpus for benchmarking `acoshf` in libmvec benchtests.
  - Data is domain-valid for `acoshf` (comment states range `(1, 3.4e+38)`), so this is a throughput/perf dataset rather than domain-error testing.

- **Important symbols/configuration**
  - Metadata header:
    - `## args: float`
    - `## ret: float`
    - `## includes: math.h`
  - Commented distribution: “Normally distributed random inputs… mean = 1, standard deviation = 4”.
  - Body: large list of C hex-float literals (`0x1...p...`), including both near-1 values and very large magnitudes.

- **Dependencies / integration role**
  - Depends on C float parsing of hex literals and `math.h` declaration compatibility.
  - Acts as a benchmark workload file for the `acoshf` vector/scalar comparison path in `benchtests/libmvec`.

- **Risks**
  - Heavy skew near lower-domain boundary vs very large outliers can bias benchmark conclusions.
  - If parser/loader assumes decimal literals or mishandles hex-floats, data fidelity breaks.
  - Little/no explicit invalid-domain coverage (`x < 1`), so robustness to domain errors is not measured here.

- **Study notes**
  - Check how many samples are near `1.0f` vs extreme exponents; `acoshf` has different numeric behavior in these regions.
  - Pair this with separate correctness tests if evaluating NaN/errno/exception behavior.

---

### FILE: `sources/base-system/glibc/benchtests/libmvec/acospi-inputs`

- **Purpose**
  - Double input corpus for benchmarking `acospi` (arccos scaled by π) behavior/performance.

- **Important symbols/configuration**
  - Metadata header:
    - `## args: double`
    - `## ret: double`
    - `## includes: math.h`
  - No explicit named workloads; single long corpus of signed hex-float values.
  - Values cluster within `[-1, 1]` with many points very close to ±1 and many tiny magnitudes (high negative exponents).

- **Dependencies / integration role**
  - Requires benchmark harness support for function `acospi` and double hex-float parsing.
  - Serves as realistic/random numeric workload for libmvec acospi benchmark path.

- **Risks**
  - Near-endpoint concentration (±1) can dominate branch/polynomial-region behavior and may not reflect uniform workload.
  - If `acospi` availability differs by platform/build flags, integration may fail or silently fall back.
  - Random corpus reproducibility depends on this file remaining unchanged.

- **Study notes**
  - Segment analysis by region (`|x|≈1`, mid-range, `|x|≈0`) to interpret timing results.
  - Compare with `acospif-inputs` to isolate float-vs-double effects.

---

### FILE: `sources/base-system/glibc/benchtests/libmvec/acospif-inputs`

- **Purpose**
  - Float input corpus for benchmarking `acospif`.

- **Important symbols/configuration**
  - Metadata header:
    - `## args: float`
    - `## ret: float`
    - `## includes: math.h`
  - Comment and workload tag:
    - `# Random inputs in [-1,1]`
    - `## name: workload-random`
  - Body is a dense list of signed float hex literals in valid domain.

- **Dependencies / integration role**
  - Used as a named benchmark workload (`workload-random`) in libmvec benchtests.
  - Relies on same input-file parser conventions as other bench datasets.

- **Risks**
  - Single named random workload may under-represent adversarial edge patterns.
  - Endpoint-heavy random draws can inflate sensitivity to implementation details near ±1.
  - Any accidental reformatting can change parsed values and benchmark comparability.

- **Study notes**
  - Since it is explicitly named, check whether harness supports multiple workload names and selection filters.
  - Good candidate baseline for regression tracking due to deterministic, fixed corpus text.

---

### FILE: `sources/base-system/glibc/benchtests/libmvec/asin-inputs`

- **Purpose**
  - Double input corpus for benchmarking `asin`.

- **Important symbols/configuration**
  - Metadata header:
    - `## args: double`
    - `## ret: double`
    - `## includes: math.h`
  - Commented generation intent:
    - “Normally distributed random inputs in range `(-1, 1)`, mean = 0, standard deviation = 1”.
  - Large signed hex-float dataset spanning interior and boundary-near domain points.

- **Dependencies / integration role**
  - Input workload for libmvec `asin` bench path, likely exercised against vector/scalar implementations.
  - Requires accurate hex-float reading and stable ordering for repeatable runs.

- **Risks**
  - Distribution claim (“normal” with clipping to `(-1,1)`) implies transformed/truncated data; benchmark mix may not be intuitive.
  - Sparse explicit boundary exactness (`±1` not obvious) may under-test endpoint handling costs.
  - As with other corpus files, parser precision assumptions are critical.

- **Study notes**
  - For performance interpretation, split samples by `|x|` buckets because `asin` approximation cost/error behavior is region-dependent.
  - Use alongside correctness-focused tests for domain/exception semantics; this file is primarily workload data, not assertions.

