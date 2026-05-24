## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-narrow-sqrt` (chunk-4acc052eb2a9-00002-of-00002)

- **Purpose**
  - This chunk is generated conformance output for `sqrt` in glibc’s auto-libm tests, focused on **narrowing/cross-format behavior** and **rounding-mode-sensitive expected results**.
  - It records expected result values and status flags, not implementation code.

- **Important symbols / configuration seen**
  - Operation variants: `sqrt downward`, `tonearest`, `towardzero`, `upward`.
  - Floating formats under comparison: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Case descriptors like `arg_fmt(a,b,c,d)` encode per-case exponent/precision-style metadata for input/result domains.
  - Status/exception markers: `inexact`, `underflow`, `overflow`, `errno-erange`, `errno-erange-ok`, `plus_infty`.
  - Known expected-failure annotations: `xfail:ibm128-libgcc`.

- **Dependencies inferred from content**
  - Depends on glibc libm test generation/execution pipeline (auto-generated expected-output format).
  - Depends on IEEE-754 rounding mode handling and floating-point exception/`errno` semantics.
  - Depends on target-specific long-double backends and toolchain behavior (`intel96`, `m68k96`, `ibm128`, and `libgcc` paths).

- **Integration role**
  - Acts as a golden-output artifact for regression testing `sqrt` across ABIs/FP formats.
  - Encodes architecture/toolchain quirks explicitly (`xfail` lines) so CI can distinguish known deviations from regressions.

- **Key risks / maintenance concerns**
  - Text-output brittleness: tiny backend rounding changes can cause large diff churn.
  - Platform drift risk: `ibm128-libgcc` xfails may hide real regressions if assumptions become stale.
  - Semantics coupling risk: changes to errno/exception policy (or test harness policy for `*-ok`) can invalidate many lines at once.
  - Partial-chunk limitation: this view has no file header/comments, so generation provenance must be confirmed from earlier chunk or harness files.

- **Study notes**
  - This chunk heavily exercises boundary regions:
    - Near `1` from above/below (`0x1.000...`, `0x1.ffff...`).
    - Near max inputs (`sqrt max`) with overflow behavior in narrower targets.
    - Near minimum normal/subnormal (`sqrt min`, `sqrt min_subnorm`) with underflow and directed-rounding asymmetry.
  - Repeated patterns show expected monotonicity under directed rounding (downward/towardzero ≤ tonearest ≤ upward) with format-specific tie outcomes.
