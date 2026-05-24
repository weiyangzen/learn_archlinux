## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-pown` (chunk `00004/00005`)

### Purpose
This chunk is generated reference output for `pown` math tests in glibc/libm.  
It records expected per-case results across floating formats and rounding modes, including exception/errno expectations.

### Important symbols / configuration visible
- Operation key: `pown <base> <integer-exponent>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- Float formats covered:
  - `binary32`, `binary64`
  - `intel96`, `m68k96`
  - `binary128`, `ibm128`
- Status annotations:
  - `inexact-ok`
  - `underflow`
  - `errno-erange` / `errno-erange-ok`
  - expected failure marks like `xfail:ibm128-libgcc`

### What this chunk stresses
- Extreme negative exponents (`-969`, `-1022`, `-16382`, `-16383`) causing tiny outputs, underflow behavior, signed zero/min-subnormal boundary behavior, and rounding-direction differences.
- Positive/negative base sign handling with odd/even exponent effects.
- Cross-format divergence in last bits and exception expectations.
- Decimal-style sanity series (`pown 10 -1` … `10 -7`) to verify predictable reciprocal powers.
- Near-1 edge inputs (`0x0.ffffffffffffffffp0`) with exponents `±1..±7`, validating sensitivity to representational and rounding edge cases.

### Dependencies / integration role
- Depends on glibc’s auto-libm test generator and test harness that parses these lines and compares runtime results.
- This file is data, not algorithmic source; it encodes oracle values used by regression tests for `pown` correctness and IEEE/errno conformance across targets.

### Risks / maintenance concerns
- Very high fragility: tiny formatting/value changes can break tests.
- Architecture/toolchain-specific behavior appears explicitly (`ibm128`, `intel96`, `m68k96`, `xfail` markers), so portability assumptions are risky.
- `xfail` entries can mask real regressions if they become stale.

### Study notes
- Treat this as canonical expected-output data for one test dimension (`pown`), not implementation logic.
- For debugging failures, compare:
  1. format,
  2. rounding mode,
  3. exception/errno tags,
  4. exact hex ulp difference.
