# Research: sources/base-system/glibc/benchtests/libmvec/exp2m1-inputs

Source group: `group-002240-b46bf550d3c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/benchtests/libmvec/exp2-inputs`

- **Purpose:** Deterministic benchmark input corpus for `exp2` (double) in `libmvec` benchtests.
- **Important symbols/configuration:**  
  - `## args: double`, `## ret: double`, `## includes: math.h`  
  - Commented distribution: normal, target range `(-1e+03, 1e+03)`, mean `0`, stddev `16`  
  - Inputs encoded as C99 hex-float literals (e.g., `0x1.029dee7ae42b8p+4`).
- **Dependencies:** Consumed by the glibc benchtest input loader/parser; relies on C/bench tooling accepting hex-float syntax and metadata headers.
- **Integration role:** Feeds reproducible scalar/vector `exp2` timing/accuracy runs; broad magnitude spread stresses normal, subnormal-adjacent, overflow/underflow behavior.
- **Risks:**  
  - Very large positive values can force overflow (`+inf`) and dominate timing paths.  
  - Very negative values can underflow toward `0`.  
  - Any malformed literal/header line would break parsing.
- **Study notes:** Dataset is long and fixed, which is good for reproducibility but can bias toward one static distribution.

## FILE: `sources/base-system/glibc/benchtests/libmvec/exp2f-inputs`

- **Purpose:** Deterministic benchmark input corpus for `exp2f` (float) in `libmvec` benchtests.
- **Important symbols/configuration:**  
  - `## args: float`, `## ret: float`, `## includes: math.h`  
  - Commented distribution: normal, range `(-1.3e+02, 1.3e+02)`, mean `0`, stddev `8`  
  - Float-precision hex literals (shorter mantissas than double file).
- **Dependencies:** Same benchtest parser/driver expectations as above, but float path.
- **Integration role:** Exercises single-precision vector/scalar implementations with values near practical overflow edge for `2^x` in float.
- **Risks:**  
  - Upper-tail samples near/above float overflow threshold can produce `+inf`; lower tail can underflow to `0`.  
  - Precision truncation is inherent (intended) and may hide edge ulp cases compared with double datasets.
- **Study notes:** Appears to be a float-rounded analogue of the double corpus, enabling cross-precision comparability.

## FILE: `sources/base-system/glibc/benchtests/libmvec/exp2m1-inputs`

- **Purpose:** Deterministic benchmark input corpus for `exp2m1` (double), i.e., `2^x - 1`.
- **Important symbols/configuration:**  
  - `## args: double`, `## ret: double`, `## includes: math.h`  
  - Same stated normal-distribution parameters as `exp2-inputs`.
  - Hex-float format identical in style.
- **Dependencies:** Same benchtest metadata/literal parser contract.
- **Integration role:** Benchmarks `exp2m1` behavior across broad magnitudes, including cancellation-sensitive small-`x` region and extreme tails.
- **Risks:**  
  - Large positive inputs can overflow to `+inf`; large negative inputs tend toward `-1`.  
  - If this corpus is reused from `exp2` (it appears so), function-specific edge cases around tiny `x` may be under-emphasized.
- **Study notes:** Reusing the same sequence across `exp2`/`exp2m1` is useful for apples-to-apples performance comparison, but less specialized for `exp2m1` numerical corner cases.

