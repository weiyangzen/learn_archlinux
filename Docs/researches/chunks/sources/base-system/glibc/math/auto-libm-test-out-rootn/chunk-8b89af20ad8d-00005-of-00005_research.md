## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-rootn` (chunk-8b89af20ad8d-00005-of-00005)

**Purpose**
- This chunk is generated oracle data for `rootn` libm tests: expected numeric results by rounding mode and FP format.
- It focuses on stress cases: very large-magnitude `n` (including near `INT64` limits), huge/saturated inputs, sign combinations, and reciprocal-root behavior (`n < 0`).

**Important symbols/configuration in the data**
- Operation label format: `= rootn <rounding> <format> <x> <n> : <expected> : inexact-ok`.
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Section markers like `rootn -max -0x1000001` / `rootn ...` group scenario families.
- `inexact-ok` indicates inexact is acceptable for these vectors (not necessarily exact arithmetic).

**Dependencies (implied by format)**
- Depends on glibc/libm test harness machinery that parses auto-generated expectation files.
- Depends on target-specific long-double families (`intel96`, `m68k96`, `ibm128`) and IEEE modes support.

**Integration role**
- Serves as cross-architecture baseline for `rootn` correctness and rounding-mode conformance.
- Captures per-format input rounding effects (for example huge literals collapsing to max finite in narrower formats), so regressions in argument reduction, sign handling, or rounding are detectable.

**Risks / maintenance concerns**
- Extremely large generated artifact; manual edits are error-prone and hard to review.
- Platform-format divergence risk: `long double` ABI differences can cause expected-value mismatch if harness/config is wrong.
- Regeneration drift risk: toolchain or generator changes may produce widespread diffs with little semantic signal.

**Study notes**
- This tail chunk heavily exercises symmetry/sign rules: `x = ±1` remains ±1 for many `n`, while `x = ±2`, `±0x1.234p50`, `±0x1.234p500`, `±0x9.8765p5000` shows monotonic rounding-bound behavior across modes.
- Very negative `n` cases validate reciprocal roots approaching 1 in magnitude and expose edge rounding differences by format.
- Repeated paired entries (`+x/-x`, `+n/-n`) are useful for quickly checking sign and reciprocal invariants during regression triage.
