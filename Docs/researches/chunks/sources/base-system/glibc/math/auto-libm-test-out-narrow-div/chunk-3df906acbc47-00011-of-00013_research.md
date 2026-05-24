### CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-narrow-div` (chunk-3df906acbc47-00011-of-00013)

**Purpose**
- This chunk is generated expected-output data for `div` tests in glibc/libm “narrow” scenarios.
- It captures per-format/per-rounding outcomes, including result hex values and floating-point exception behavior.

**Important symbols / configuration observed**
- Test record shape:  
  `= div <rounding-mode> <fp-format>:arg_fmt(<...>) <lhs> <rhs> : <result> : <flags>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Frequent status flags/tags: `inexact`, `underflow`, `underflow:before-rounding`, `errno-erange`, `errno-erange-ok`, `missing-underflow:arg-ibm128`.
- `arg_fmt(...)` appears to encode test-case generation parameters (precision/exponent-style metadata).

**Dependencies / integration role**
- Depends on the libm test generator/harness that emits canonical expected text.
- Used as a golden reference for regression checks of division behavior across architectures/FP ABIs and rounding modes.
- Integrates with CI/test comparison logic where exact textual match (including flags) is significant.

**Risks / fragility**
- Highly platform-sensitive: `intel96`/`m68k96`/`ibm128` differ in rounding and exception expectations.
- Underflow/`errno` semantics are subtle (`before-rounding` vs final result), making updates easy to break.
- Output is large and repetitive; manual edits are error-prone.
- Chunk ends mid-record, so local interpretation near EOF is incomplete.

**Study notes**
- This slice emphasizes boundary cases:
  - near-1 quotients with tiny ULP differences,
  - subnormal/underflow zones (`~2^-126`, `~2^-1022`),
  - signed-zero and sign-propagation cases.
- A recurring pattern: same operands produce different last-bit outcomes by rounding mode and format, while flags remain `inexact`/`underflow`-driven.
