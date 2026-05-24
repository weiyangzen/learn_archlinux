## `sources/base-system/glibc/math/auto-libm-test-out-cospi` (chunk 3/4)

**Purpose**
- Auto-generated numeric oracle/output dataset for `cospi` tests in glibc `math`.
- Encodes expected results plus FP-exception expectations across rounding modes and FP formats.

**Important symbols / configuration seen**
- Record pattern: `= cospi <rounding> <format> <input> : <expected> : <status>`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags: mostly `inexact-ok`; known expected failures marked `xfail:ibm128-libgcc`.
- Section headers like `cospi 1.51`, `cospi -100.49`, large hex inputs, etc., group nearby cases.

**Dependencies**
- Depends on platform FP semantics (rounding control, long-double ABI variants, quad formats).
- Depends on libm test harness/parser conventions for this line format and `xfail` annotations.

**Integration role**
- Serves as conformance data for `cospi` across architectures/toolchains.
- Captures edge behavior near representable-neighbor inputs, sign symmetry (`x` vs `-x`), and huge-magnitude argument-reduction cases.

**Risks / caveats**
- This is a partial chunk; final lines are truncated, so local completeness cannot be assumed.
- Architecture/toolchain-specific expected-failure tags (`ibm128-libgcc`) must be preserved; stripping them would create false regressions.
- Many huge-input cases collapse to `0x1p+0`; sensitive to argument-reduction implementation details and rounding metadata.

**Study notes**
- The data intentionally probes adjacent hex inputs (e.g., `...c28`, `...c29`, long repeating hex) to expose 1-ulp boundary flips by rounding mode.
- Positive/negative blocks are paired, useful for checking evenness expectations of cosine-like behavior after `pi` scaling.
- Large-exponent tests (`+48`, `+60`, `+108`) are key for validating reduction quality and backend consistency across FP types.
