## `sources/base-system/glibc/math/auto-libm-test-out-jn` (chunk `chunk-323fbc0bf3ac-00002-of-00002`)

### Purpose
This chunk is generated expected-output data for `libm` tests of `jn` (Bessel function of integer order), focused on extreme tiny negative inputs and IEEE rounding-mode behavior.

### Important symbols / configuration
- Function under test: `jn`
- Order parameter shown: `10`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`
- Floating formats/targets: `m68k96`, `binary128`
- Inputs are subnormal-scale magnitudes (for example `-0x8p-16448`, `-0x4p-16496`)
- Expected result pattern:
  - Most modes: `0x0p+0`
  - `upward`: smallest positive nonzero value for the format (`0x4p-16448` for `m68k96`, `0x4p-16496` for `binary128`)
- Expected status annotations: `inexact-ok`, `underflow`, and `errno-erange` / `errno-erange-ok`

### Dependencies
- glibc `libm` test harness/parser for `auto-libm-test-out-*` files
- Correct FPU rounding-mode control and exception/errno behavior
- Architecture-specific long-double representations (`m68k96`) and `binary128` support

### Integration role
Acts as a golden-reference fragment for regression testing: runtime `jn` results plus floating-point side effects are compared against these lines to validate conformance across formats and rounding modes.

### Risks
- Highly sensitive to platform FP semantics; small runtime/compiler/FPU differences can cause test mismatches.
- `errno` expectations (`errno-erange` vs `errno-erange-ok`) are easy to regress if underflow/error signaling changes.
- The chunk is partial; interpretation depends on surrounding file context and harness rules (for example line-prefix semantics like `=`).

### Study notes
- This section confirms directed-rounding behavior near underflow: `upward` preserves a minimal positive result where other modes flush to zero.
- Good place to verify consistency between `m68k96` and `binary128` exponent minima handling in `jn` under subnormal inputs.
