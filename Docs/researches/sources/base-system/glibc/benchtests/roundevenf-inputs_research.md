# Research: sources/base-system/glibc/benchtests/roundevenf-inputs

Source group: `group-002223-df7ee8114040`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/benchtests/remainder-inputs`
- **Purpose:** Input corpus for double-precision `remainder` benchtests, focused on hard numeric regimes.
- **Key configuration/symbols:** Metadata header (`## args: double:double`, `## ret: double`, `## includes: math.h`) plus three named datasets: `workload-subnormals`, `workload-normal`, `workload-close-exponents`.
- **Dependencies:** `math.h`; consumed by glibc benchtest data-loader conventions (`## name:` blocks and comma-separated pairs).
- **Integration role:** Feeds deterministic `(x, y)` pairs to benchmark throughput/correctness-sensitive paths in `remainder` implementations.
- **Risks:** Very large static corpus is hard to audit manually; coverage is skewed to denormal/exponent-edge behavior and may under-represent typical app distributions.
- **Study notes:** `workload-close-exponents` likely targets cancellation/quotient-rounding edge cases; `subnormals` targets gradual underflow handling and exceptional slow paths.

### `sources/base-system/glibc/benchtests/remainderf-inputs`
- **Purpose:** Float-precision companion corpus for `remainderf` benchmarks.
- **Key configuration/symbols:** `## args: float:float`, `## ret: float`, `## includes: math.h`; same workload taxonomy (`subnormals`, `normal`, `close-exponents`) as the double file.
- **Dependencies:** `math.h` and the same benchtest input parser format.
- **Integration role:** Enables apples-to-apples benchmarking against the double set while stressing single-precision-specific rounding/denormal behavior.
- **Risks:** Some values may collapse to identical bit patterns in `float`, reducing effective diversity versus textual variety; still deterministic and reproducible.
- **Study notes:** Good dataset for spotting vector/scalar path divergence in `remainderf` under denormal handling and near-equal exponent quotients.

### `sources/base-system/glibc/benchtests/rint-inputs`
- **Purpose:** Minimal directed cases for double `rint`.
- **Key configuration/symbols:** `## args: double`, `## ret: double`, `## includes: math.h`; includes tie cases (`±78.5`) and large magnitude cases (`±4503599627370497.0`).
- **Dependencies:** `math.h`; relies on current rounding mode semantics of `rint`.
- **Integration role:** Smoke/regression-style benchmark inputs for tie behavior and large-value behavior around integer representability.
- **Risks:** Very small sample size; not representative for performance profiling.
- **Study notes:** The large value is around binary64 integer-precision boundaries, useful for checking “already integral in representation” handling.

### `sources/base-system/glibc/benchtests/rintf-inputs`
- **Purpose:** Float version of directed `rintf` cases.
- **Key configuration/symbols:** `## args: float`, `## ret: float`, `## includes: math.h`; same four literals as double file.
- **Dependencies:** `math.h`; float conversion rules at compile/load time matter for literal rounding.
- **Integration role:** Basic parity check between float and double benchmark harnesses for `rint*`.
- **Risks:** Large literal (`4503599627370497.0`) is far beyond exact integer granularity for float, so it mainly tests “large already-rounded float” behavior.
- **Study notes:** Useful for confirming mode-sensitive rounding calls still avoid unnecessary work on huge finite floats.

### `sources/base-system/glibc/benchtests/roundeven-inputs`
- **Purpose:** Directed inputs for double `roundeven` behavior across sign, tie, near-tie, and large magnitudes.
- **Key configuration/symbols:** `## args: double`, `## ret: double`, `## includes: math.h`; includes `±0`, small fractions, exact half (`±0.5`, `±123.5`), near-integers, and very large exponents (`1e15`, `-1e30`, `1e200`).
- **Dependencies:** `math.h`; assumes `roundeven` symbol availability in this glibc tree.
- **Integration role:** Compact functional/benchmark sanity dataset for banker’s rounding semantics.
- **Risks:** Limited breadth; does not include NaN/Inf/subnormal explicit cases.
- **Study notes:** Halfway cases are the core signal here; large magnitudes validate no-op behavior when mantissa can no longer represent fractional increments.

### `sources/base-system/glibc/benchtests/roundevenf-inputs`
- **Purpose:** Float analogue of `roundeven` directed cases.
- **Key configuration/symbols:** `## args: float`, `## ret: float`, `## includes: math.h`; suffixed literals and similar tie/near-tie coverage (`±0.5f`, `±123.5f`, etc.).
- **Dependencies:** `math.h`; float literal rounding by compiler/parser influences exact bit patterns.
- **Integration role:** Confirms single-precision `roundevenf` behavior on canonical banker’s-rounding examples.
- **Risks:** Dataset omits exceptional values and is small for performance characterization.
- **Study notes:** Includes very large `float` literals (`1e15f`, `-1e30f`) to ensure stability in high-exponent regions.

### `sources/base-system/glibc/benchtests/rsqrt-inputs`
- **Purpose:** Large random corpus for double reciprocal-square-root benchmark paths.
- **Key configuration/symbols:** `## args: double`, `## ret: double`, `## includes: math.h`; comment explicitly says random inputs in `[0.5, 2)`.
- **Dependencies:** `math.h`; consumed by bench harness reading one argument per line.
- **Integration role:** Measures `rsqrt`-related kernels with normalized positive inputs typical for iterative/refinement algorithms.
- **Risks:** No zero/negative/subnormal/NaN/Inf cases, so exceptional-path performance/correctness is not exercised here.
- **Study notes:** Range `[0.5,2)` is ideal for normalization-invariant benchmarking and minimizes exponent-scaling noise.

### `sources/base-system/glibc/benchtests/rsqrtf-inputs`
- **Purpose:** Float counterpart of rsqrt random workload.
- **Key configuration/symbols:** `## args: float`, `## ret: float`, `## includes: math.h`; same stated random domain `[0.5,2)`.
- **Dependencies:** `math.h`; bench parser for single-argument float lists.
- **Integration role:** Supports single-precision rsqrt benchmarking under normalized positive domain assumptions.
- **Risks:** Like the double set, it avoids exceptional values and may overfit to normalized-domain fast paths.
- **Study notes:** Good for throughput comparison against `rsqrt-inputs`; not sufficient alone for edge-case validation.

