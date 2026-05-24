## `sources/base-system/glibc/stdlib/tst-strtod-round-data.h` (chunk `00002-of-00003`)

### Purpose
This chunk is pure test-vector data for `strto*` rounding validation. It defines many `TEST(...)` records with extreme numeric literals and expected converted results, focused on boundary behavior near underflow/subnormal ranges.

### Important symbols/configuration visible here
- `TEST("...")` macro invocations are the core structure.
- Inputs include:
  - Very long decimal literals (thousands of digits, tiny exponents like `e-4951`, `e-4952`, `e-4966`)
  - Hex float literals (`0x1p-150`, `-0x0.7p-1074`, etc.)
- Expected outputs are encoded as hex FP constants (`0x4p-1076`, `0x8p-16448`, `0x1p-16444`, `0x0p+0`, signed zeros).
- Repeated boolean fields appear to encode per-case status flags (e.g., exact/tie/underflow/inexact-style outcomes) and/or per-target-mode applicability.

### Dependencies
- This header depends on an external `TEST` macro definition (likely from the driver test source).
- No logic is implemented here; it is consumed by a runtime test harness that parses fields and compares conversion results/FP exception expectations.

### Integration role
- Feeds deterministic, high-precision oracle data into glibc’s `strtof/strtod/strtold` rounding tests.
- Covers multiple floating formats and edge thresholds in one unified dataset.
- Acts as regression protection for parser/rounding changes, especially around halfway and denormal boundaries.

### Risks
- Extremely brittle to accidental edits: a single digit change can invalidate expected rounding.
- Easy to corrupt during formatting/wrapping because literals are split across many adjacent string fragments.
- Architecture/`long double`-format sensitivity is implicit; wrong assumptions can cause false failures if harness gating is incorrect.
- Boolean-field semantics are not self-evident in this chunk alone, raising maintenance/debug cost.

### Study notes
- This chunk heavily targets “just below / exact tie / just above” triplets around subnormal minima.
- Recognizable boundary probes:
  - float-like: around `2^-149` (`0x1p-150`, `-0x0.7p-149`)
  - double-like: around `2^-1074` and decimal `~e-324`
  - extended/quad-like: around `2^-16445` and decimal `~e-495x` / `e-4966`
- Signed-zero expectations are explicitly tested, confirming sign handling for underflow-to-zero paths.
