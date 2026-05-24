# Research: sources/base-system/glibc/math/auto-libm-test-out-log2

Source group: `group-002451-1ba26be43073`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/math/auto-libm-test-out-log2`

**Purpose**
- Auto-generated `log2` conformance data for glibc libm tests.
- Encodes expected results across rounding modes and floating-point formats, mainly for positive-domain accuracy and boundary behavior.

**Important symbols / configuration**
- Case header format: `log2 <label-or-input>` (examples: `1`, `e`, `min`, `max`, `min_subnorm`).
- Result row format:  
  `= log2 <rounding> <format> <input_hex> : <expected_hex> : inexact-ok`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status marker seen throughout: `inexact-ok` (inexact permitted/expected for those vectors).

**Dependencies**
- Depends on IEEE-754 semantics (rounding-mode behavior and format-specific precision).
- Coupled to glibc’s libm test harness/parser that consumes this exact text schema.
- Depends on target ABI/architecture FP formats (notably `intel96`, `m68k96`, `ibm128`).

**Integration role**
- Serves as a golden-output/reference vector set for `log2` regression testing.
- Verifies consistency across types and rounding directions, including edge inputs and near-ULP neighbors.
- Helps detect algorithmic or codegen regressions in libm implementations per architecture.

**Risks**
- Golden-file brittleness: benign numeric-format churn can look like regressions.
- Cross-arch sensitivity: extended/IBM formats can diverge subtly if parsing/rounding handling changes.
- Large, repetitive dataset is easy to mis-diff; tooling support is required for meaningful review.
- Scope in this file is mostly positive inputs; negative/zero/NaN/Inf exception-path validation likely lives elsewhere.

**Study notes**
- High-value regions covered: exact powers of two (`1`, `2`, `16`, `256`), near-1 values (`1±ulp` in multiple precisions), and extrema (`min`, `min_subnorm`, `max`).
- Near-boundary clusters (many adjacent hex literals) are designed to probe rounding breakpoints.
- Practical reading strategy: inspect per-case deltas across rounding modes first, then compare across formats for precision/ULP trends.

