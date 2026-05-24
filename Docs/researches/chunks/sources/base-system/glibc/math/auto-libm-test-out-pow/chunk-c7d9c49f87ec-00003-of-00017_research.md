## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-pow` (bytes 524288–786432)

**Purpose**
- This chunk is expected-output data for glibc `pow` libm tests, not implementation code.
- It records reference outcomes for `pow` under many floating-point formats, rounding modes, and boundary-value inputs (especially overflow/underflow edges).

**Important symbols / configuration visible in the chunk**
- Line pattern: `= pow <rounding> <format> <base> <exp> : <result> : <flags>`.
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags include: `inexact-ok`, `overflow`, `underflow`, `errno-erange`, `errno-erange-ok`.
- Known expected failures are annotated with `xfail:ibm128-libgcc`.

**Observed test focus in this chunk**
- Large-magnitude exponentiation with negative base (for example `pow -2.0 ...`) near representable maxima.
- Sign-sensitive behavior for odd/even or non-integer exponents of negative bases (negative infinity vs positive infinity, negative zero vs zero).
- Directed-rounding boundary behavior at overflow/underflow cutoffs.
- `pow -max ...` cases stressing reciprocal-like decay (`negative exponents`) and growth (`positive exponents`), with explicit signed-zero/subnormal expectations.

**Dependencies / coupling inferred from content**
- Coupled to glibc libm test harness and platform FP environment (rounding mode control, exception/errno reporting).
- Depends on target long-double ABI variants (`intel96`, `m68k96`, `ibm128`) and compiler/runtime behavior (`libgcc`) for IBM 128-bit paths.
- Assumes IEEE-style special values and signed zero handling in result comparison.

**Integration role**
- Acts as a golden-output oracle for regression testing `pow`.
- Enables architecture- and mode-specific validation, including tolerated divergences (`xfail`) where backend/runtime is known to differ.
- Guards correctness of edge semantics: overflow/underflow direction, errno behavior, and sign of infinities/zeros.

**Risks**
- High brittleness: tiny numeric or formatting differences can fail comparisons.
- `xfail:ibm128-libgcc` entries can mask real regressions if not periodically revalidated.
- Cross-platform portability risk: results tightly depend on FP mode, ABI, and runtime details.
- Large auto-generated files are hard to review manually; accidental churn is easy.

**Study notes**
- Read each case as: operation context + expected numeric result + exception/errno policy.
- Grouping is scenario-driven (`pow -2.0 ...`, `pow -max -2`, `pow -max 3`, etc.), useful for mapping to mathematical behavior classes.
- This is a partial chunk; final interpretation should be combined with adjacent chunks for full scenario continuity.
