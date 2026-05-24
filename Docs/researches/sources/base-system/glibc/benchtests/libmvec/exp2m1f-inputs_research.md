# Research: sources/base-system/glibc/benchtests/libmvec/exp2m1f-inputs

Source group: `group-002241-a51a12d2ec99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/benchtests/libmvec/exp2m1f-inputs`

- **Purpose**: Static benchmark input corpus for `exp2m1f`-style float tests in libmvec benchtests.
- **Important symbols/config**:
  - `## args: float`
  - `## ret: float`
  - `## includes: math.h`
  - Distribution note: normal, range `(-1.3e+02, 1.3e+02)`, mean `0`, stddev `8`.
  - Body is a long list of hexadecimal float literals.
- **Dependencies**: Parsed by glibc benchtest data-loader logic; tied to math/libmvec benchmark entrypoints and `math.h` declarations.
- **Integration role**: Provides deterministic, pre-generated inputs for repeatable vector math throughput/latency measurement (not correctness oracle values, only arguments).
- **Risks**:
  - Extreme tails can trigger overflow/underflow behavior in `2^x - 1`, which may dominate timing on some implementations.
  - If benchmark harness expectations change, this free-form numeric list has no schema/version marker beyond comment headers.
  - Distribution is fixed; may not represent real-world workloads.
- **Study notes**:
  - Keep in mind this dataset targets performance stability and stress coverage.
  - Hex-float encoding avoids decimal parsing ambiguity and preserves exact float literals.

---

## `sources/base-system/glibc/benchtests/libmvec/expf-inputs`

- **Purpose**: Input dataset for benchmarking `expf` vector/scalar paths.
- **Important symbols/config**:
  - `## args: float`
  - `## ret: float`
  - `## includes: math.h`
  - Distribution note: normal, range `(-87, 88)`, mean `0`, stddev `8`.
- **Dependencies**: Same benchtest ingestion path as other libmvec input files; function under test relies on `math.h` interface.
- **Integration role**: Feeds `expf` benchmarks with deterministic samples near practical float-exponential limits while still centered around typical values.
- **Risks**:
  - Upper-end samples near documented max range may provoke overflow to `+Inf`, affecting both timing and comparability across hardware.
  - Lower-end samples may underflow toward `0`, which can flatten performance differences.
  - Commented range and actual values must stay synchronized; no automatic validation is visible in-file.
- **Study notes**:
  - Compared with `exp2m1f-inputs`, this file uses tighter range tuned for `expf` dynamic limits.
  - Good candidate when examining “near-overflow” path cost in vectorized implementations.

---

## `sources/base-system/glibc/benchtests/libmvec/expm1-inputs`

- **Purpose**: Double-precision benchmark input set for `expm1` (`exp(x) - 1`) paths.
- **Important symbols/config**:
  - `## args: double`
  - `## ret: double`
  - `## includes: math.h`
  - Distribution note: normal, range `(-7.1e+02, 7.1e+02)`, mean `0`, stddev `16`.
  - Hex double literals with high precision.
- **Dependencies**: Consumed by benchtest harness; coupled to `expm1` benchmark targets in libmvec and `math.h` signatures.
- **Integration role**: Stresses both small/near-zero and extreme-magnitude `expm1` behavior in performance runs, including regions close to double overflow boundaries.
- **Risks**:
  - Near `+710`, `expm1` is at/near overflow territory for double; benchmark results can be sensitive to exceptional-path handling.
  - Near large negative inputs, results approach `-1`, potentially exercising different micro-paths than central distribution.
  - Large static corpus is hard to audit manually; accidental edits are difficult to detect without tooling.
- **Study notes**:
  - `expm1` is numerically special near zero; this wide-range dataset is mainly for performance breadth, not focused numerical-accuracy characterization.
  - Precision-preserving hex literals are important here because double-path micro-benchmarks can be sensitive to exact bit patterns.

