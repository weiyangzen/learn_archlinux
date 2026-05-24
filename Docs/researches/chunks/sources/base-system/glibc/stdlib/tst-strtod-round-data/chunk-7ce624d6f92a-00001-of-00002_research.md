## CHUNK: `sources/base-system/glibc/stdlib/tst-strtod-round-data` (bytes 0–262144)

### Purpose
This chunk is a **test-vector dataset** for `strtod`-family rounding tests (inferred from filename `tst-strtod-round-data`). It contains thousands of numeric literals designed to stress decimal/hex parsing and rounding behavior at edge boundaries.

### Important symbols / configuration patterns
- No code symbols; content is line-based numeric literals.
- Repeated “neighbor” triples around rounding ties:
  - `...499`, `...500`, `...501`
  - exact boundary with ±epsilon variants.
- Mixed formats:
  - Decimal scientific notation (`e±N`)
  - Hex float notation (`0x1p-150`, `-0x0.7p-1074`)
  - Signed values and very long mantissas.
- Clear boundary-focused values for multiple FP ranges:
  - Near `1.0` with tiny deltas.
  - Around `float`/`double` maxima and subnormals (e.g., ~`3.402823...e38`, ~`1.797693...e308`, ~`e-45`, ~`e-324`).
  - Very large exponent-magnitude cases (`e-4951`, huge integer-like mantissas), likely targeting extended formats.

### Dependencies
- Consumed by a test harness in glibc `stdlib` tests (line-by-line input data).
- Indirectly depends on runtime conversion routines (`strtof/strtod/strtold`) and rounding-mode handling in the associated test program.

### Integration role
- Acts as canonical input corpus for regression/precision testing.
- Separates test data from test logic, allowing deterministic replay across architectures/libc builds.

### Risks
- **Order/line integrity is critical**: reordering/removing lines can desynchronize expected test behavior.
- Minor textual edits (trailing digits, sign, exponent, trailing zeros) can change expected rounding outcomes.
- Extremely long literals may expose parser/performance/locale-sensitive behavior; accidental formatting normalization is dangerous.

### Study notes
- Treat as immutable golden data.
- When analyzing failures, group by literal families:
  1. near-1.0 tie cases,
  2. max finite boundaries,
  3. subnormal/underflow boundaries,
  4. hex-float boundary probes.
- This is only **chunk 1/2**; final conclusions about coverage should wait for the second chunk.
