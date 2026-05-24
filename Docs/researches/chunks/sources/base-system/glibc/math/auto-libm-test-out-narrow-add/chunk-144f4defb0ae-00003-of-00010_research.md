## `sources/base-system/glibc/math/auto-libm-test-out-narrow-add` (CHUNK `chunk-144f4defb0ae-00003-of-00010`)

**Purpose**
- This chunk is an auto-generated expected-results dataset for `add` in glibc/libm “narrow” tests.
- It records per-case outcomes across rounding modes and FP formats, especially around denorm/subnormal and underflow boundaries.

**Important symbols / configuration patterns**
- Record shape:  
  `= add <rounding> <format>:arg_fmt(...) <arg1> <arg2> : <result> : <flags>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Frequent status tags:
  - `inexact`, `underflow`, `errno-erange`
  - `underflow:before-rounding`, `errno-erange-ok:before-rounding`
  - `underflow-ok:arg-ibm128`
  - `xfail:ibm128-libgcc`
  - section markers like `missing-underflow:arg-ibm128`
- Test families in this chunk focus on:
  - cancellation to signed zero (`-0x0p+0` vs `0x0p+0`)
  - min/subnormal interactions (`min_subnorm`, `-min_subnorm`)
  - tiny addends near `p-16384`, `p-16448`, `p-16496`, and binary64 min-subnormal scale (`p-1076`).

**Dependencies**
- glibc libm test generator/harness (auto-output consumer/producer).
- IEEE-754 behavior + platform-specific extended formats (`intel96`, `m68k96`, `ibm128`).
- FENV rounding-mode control and errno/exception reporting.
- `libgcc` behavior for `ibm128` paths (explicitly referenced by `xfail:ibm128-libgcc`).

**Integration role**
- Acts as oracle data for regression checks: runtime test outputs are matched against these expected lines.
- Captures cross-arch and cross-format behavioral contracts, including known exceptions/xfails.

**Risks**
- High brittleness across toolchain/arch/libgcc changes, especially for `ibm128`.
- Signed-zero and underflow-before-rounding distinctions can cause subtle false regressions.
- `xfail` annotations may mask newly introduced regressions if not reviewed periodically.
- Chunk ends mid-line (`...inexact underfl`), so this is a partial view; conclusions must stay local to shown records.

**Study notes**
- Treat `arg_fmt(...)` as generator metadata for operand construction; infer only from shown operands/results.
- For debugging failures, first classify by rounding mode + format, then check whether mismatch is in value, flags, or `errno`.
- `missing-underflow:arg-ibm128` markers indicate known expectation-policy gaps worth tracking separately from arithmetic mismatches.
