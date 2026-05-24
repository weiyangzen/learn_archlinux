## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-narrow-add` (chunk-144f4defb0ae-00009-of-00010)

### Purpose
This chunk is generated **expected-output data** for glibc/libm “narrow add” tests. It enumerates floating-point addition cases and expected results across rounding modes and FP formats, including exception annotations (mostly `inexact`).

### Important symbols / configuration visible in chunk
- Operation tag pattern: `= add <rounding-mode> <format>:arg_fmt(...) <a> <b> : <expected> : <flags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Case headers like `add 1 ...`, `add -0x1... -min_subnorm` mark grouped scenarios.
- `arg_fmt(...)` parameters vary (e.g., precision/exponent-related tuples), driving boundary-case generation.
- Frequent boundary operands:
  - values near `±1` with tiny increments/decrements,
  - min-subnormal-scale terms (`-149`, `-1074`, `-16445` families),
  - representability edges near ULP transitions.
- Flags: mostly `inexact`; some lines have empty flag field (exact or no reported exception for that format/case).

### Dependencies
- Depends on glibc’s auto-generated libm test pipeline and canonical hexadecimal FP formatting.
- Semantically depends on IEEE-754 rounding behavior and per-format semantics (including platform-specific extended/IBM formats).
- Consumed by test harness/parser expecting this exact textual schema.

### Integration role
Acts as an oracle/baseline artifact for regression testing: implementation outputs are compared against these lines to verify rounding and exception behavior across formats and modes.

### Risks / pitfalls
- Extremely large, repetitive artifact: easy to introduce accidental edits and noisy diffs.
- Architecture/format-specific expectations (`intel96`, `m68k96`, `ibm128`) can fail if toolchain/ABI assumptions change.
- Parsing is brittle if separators/spacing/hex formatting drift.
- This chunk is a partial view and ends mid-record, so single-line interpretation near boundaries can be incomplete.

### Study notes
- Highest-value reading strategy is by **pattern families**:
  1. same operands across rounding modes,
  2. same case across all FP formats,
  3. ULP-boundary sign flips (`+tiny` vs `-tiny`).
- Focus on where `tonearest` diverges from directional modes and where negative operands flip “upward/downward” intuition.
- Keep a small table for one representative case across formats to understand precision ladder effects.
