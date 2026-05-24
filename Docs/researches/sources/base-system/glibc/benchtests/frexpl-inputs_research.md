# Research: sources/base-system/glibc/benchtests/frexpl-inputs

Source group: `group-002218-e098a40f10c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/glibc/benchtests/fmod-inputs`
- **Purpose:** Input corpus for `fmod(double, double)` microbenchmarks in glibc `benchtests`.
- **Important symbols/configuration:**  
  `## args: double:double`, `## ret: double`, `## includes: math.h`; workload blocks: `workload-subnormals`, `workload-normal`, `workload-close-exponents`.
- **Dependencies:** Relies on bench harness parsing this text format and invoking `fmod` from libm (`math.h` contract).
- **Integration role:** Supplies deterministic operand pairs for timing `fmod` across edge-heavy regimes.
- **Risks:**  
  Subnormal-heavy set can be highly platform/FP-mode sensitive (FTZ/DAZ effects).  
  No expected-output annotations here, so this file is benchmark stimulus, not standalone correctness oracle.
- **Study notes:**  
  `workload-subnormals` targets denormal handling near `2^-1022`.  
  `workload-normal` spans very wide exponent separations.  
  `workload-close-exponents` stresses same-scale operands where reduction steps can be branch-sensitive.

### `sources/base-system/glibc/benchtests/fmodf-inputs`
- **Purpose:** Float-precision counterpart corpus for `fmodf(float, float)` benchmarks.
- **Important symbols/configuration:**  
  `## args: float:float`, `## ret: float`, `## includes: math.h`; same workload taxonomy: subnormals/normal/close-exponents.
- **Dependencies:** Bench parser + libm float API path (`fmodf`).
- **Integration role:** Enables cross-precision performance comparison versus `fmod` while preserving workload shape.
- **Risks:**  
  Float subnormal region (`~2^-126` and below) is especially vulnerable to hardware mode differences.  
  Hex-float literals are precise, but benchmark behavior still depends on runtime FP environment.
- **Study notes:**  
  Operand distributions mirror `fmod-inputs` design intent with narrower mantissa/exponent range.

### `sources/base-system/glibc/benchtests/frexp-inputs`
- **Purpose:** Input list for `frexp(double, int*)` benchmarking.
- **Important symbols/configuration:**  
  `## args: double:<int*>`, `## ret: double`, `## includes: math.h`; one named workload: `workload-random-m20-p20`; comment says random values in `[-20, 20]`.
- **Dependencies:** Harness must pass an exponent out-pointer and consume normalized mantissa result.
- **Integration role:** Measures decomposition cost of `frexp` on moderate-magnitude random inputs.
- **Risks:**  
  Range is narrow vs full IEEE domain; may underrepresent extreme exponent/denormal paths for `frexp`.  
  Benchmark-only data (no inline expected mantissa/exponent pairs).
- **Study notes:**  
  Good for typical-value throughput; pair with separate edge-case corpora if studying robustness/perf cliffs.

### `sources/base-system/glibc/benchtests/frexpf-inputs`
- **Purpose:** Float version corpus for `frexpf(float, int*)`.
- **Important symbols/configuration:**  
  `## args: float:<int*>`, `## ret: float`, `## includes: math.h`; same workload name `workload-random-m20-p20`.
- **Dependencies:** Bench harness float path + exponent pointer handling.
- **Integration role:** Precision-scaled comparison point against `frexp`/`frexpl`.
- **Risks:**  
  Same narrow-range representativeness issue as double file.  
  Float rounding of listed literals can change exact bit-patterns vs double/long-double variants.
- **Study notes:**  
  Dataset appears aligned with `frexp-inputs`, useful for apples-to-apples cross-type timing.

### `sources/base-system/glibc/benchtests/frexpl-inputs`
- **Purpose:** Long-double corpus for `frexpl(long double, int*)`.
- **Important symbols/configuration:**  
  `## args: long double:<int*>`, `## ret: long double`, `## includes: math.h`; workload `workload-random-m20-p20`.
- **Dependencies:** Bench harness long-double ABI path and `frexpl` implementation.
- **Integration role:** Covers extended-precision decomposition performance in same input family.
- **Risks:**  
  Long-double format is target-dependent (e.g., x86 80-bit vs other ABIs), so comparability across systems is limited.  
  Input range again avoids many exponent-edge paths.
- **Study notes:**  
  Best interpreted alongside target ABI docs and corresponding `frexpl` implementation details.

### `sources/base-system/glibc/benchtests/hypot-inputs`
- **Purpose:** Stress corpus for `hypot(double, double)` benchmarking across almost full double dynamic range.
- **Important symbols/configuration:**  
  `## args: double:double`, `## ret: double`, `## includes: math.h`; workload `workload-random`; comment: absolute values in `[DBL_MIN, DBL_MAX]`, ~85% exponent proximity within ±1.
- **Dependencies:** Bench harness + libm `hypot` scaling/overflow-safe path.
- **Integration role:** Exercises numerically sensitive magnitude combinations relevant to `hypot`’s scaling logic.
- **Risks:**  
  Extreme-range operands can expose architecture-specific slow paths and tiny reproducibility differences.  
  Sign diversity is included though `hypot` is magnitude-based; useful for input realism but not mathematically necessary.
- **Study notes:**  
  The “close exponents” bias is intentional for common-case scaling behavior, while remaining tuples probe far-apart exponents and edge handling.

