## CHUNK Research Notes: `sources/base-system/glibc/math/auto-libm-test-out-fma` (chunk 1/8)

### Purpose
This is an auto-generated expected-results dataset for `fma` (`x*y+z` with single rounding) in glibc/libm tests. It enumerates many input triples and records expected outputs plus FP status/errno expectations across rounding modes and floating formats.

### Important symbols / configuration in this chunk
- **Rounding modes:** `downward`, `tonearest`, `towardzero`, `upward`.
- **FP formats covered:** `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- **Per-case metadata tokens:**
  - `xfail-rounding:ibm128-libgcc` / `xfail:ibm128-libgcc` (known expected failures)
  - `missing-errno` (known errno behavior gap)
  - exception/errno expectations like `inexact`, `underflow`, `errno-erange`, `errno-erange-ok`.
- **Observed focus areas in this chunk:**
  - Signed-zero behavior (`+0` vs `-0`) under different rounding modes.
  - Max/min magnitude boundaries and subnormal/underflow regions.
  - Cross-format consistency checks for `fma` output and flags.

### Dependencies
- Glibc libm test harness/parser for this output format.
- IEEE-754 semantics and `fenv` rounding control.
- Architecture-specific `long double` behavior (`intel96`, `m68k96`) and quad/IBM128 implementations.
- `libgcc` soft-float paths for `ibm128` (explicitly called out by xfail tags).

### Integration role
This file acts as a **golden oracle** for regression/conformance testing of `fma` in glibc math tests. CI/test runs compare runtime results against these lines to validate numerical result, sign-of-zero rules, exception flags, and errno handling per format+rounding mode.

### Risks / caveats
- **XFAIL masking risk:** expected-fail entries (especially `ibm128-libgcc`) can hide real regressions if not periodically reevaluated.
- **Toolchain/arch sensitivity:** outputs depend on FP backend and format implementation details.
- **Errno conformance ambiguity:** repeated `missing-errno` indicates known standards/implementation mismatch zones.
- **Partial view risk:** this is only chunk `1/8` and ends mid-record, so full-case coverage/context is incomplete here.

### Study notes
- Treat each block as:
  1. case header (`fma a b c [annotations]`)
  2. matrix of expected results by rounding mode and type.
- Signed-zero expectations are nontrivial and strongly rounding-mode dependent; these lines are high-value when debugging subtle `fma` regressions.
- Underflow sections are effectively a stress map for denormal handling and errno/flag policy across FP formats.
