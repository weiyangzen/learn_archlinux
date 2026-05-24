## `sources/base-system/glibc/math/auto-libm-test-out-rootn` (chunk 4/5) — research notes

### Purpose
- This chunk is generated **expected-output data** for glibc `rootn` math tests, not algorithm implementation code.
- It encodes reference results for many `(x, n)` pairs at extreme magnitudes, including very large positive/negative integer `n`.

### Important symbols / configuration visible in this chunk
- Test record shape:
  - `= rootn <rounding-mode> <fp-format> <x> <nLL> : <expected> : <status-flags>`
- Rounding modes exercised:
  - `downward`, `tonearest`, `towardzero`, `upward`
- FP format variants exercised:
  - `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status annotations:
  - Frequent `inexact-ok`
  - Underflow/error expectations in some reciprocal-root cases: `underflow`, `errno-erange-ok`
- Scenario headers mark boundary families:
  - `rootn max ...`, `rootn -max ...`, `rootn max -...`, `rootn -max -...`

### Dependencies and assumptions
- Depends on glibc’s auto-libm test generator/runner conventions and on per-architecture FP format support.
- Assumes correct handling of IEEE-754 rounding modes and exception behavior across formats.
- Uses hex-float literals extensively (`0x...p...`) as canonical expected values.

### Integration role
- Serves as a **golden oracle** for regression tests of `rootn` in libm.
- Validates cross-format consistency and directed-rounding correctness near overflow/underflow edges and huge-root-index limits.
- Helps catch subtle architecture-specific regressions (especially `intel96`/`m68k96`/`ibm128` differences).

### Risks / review focus
- High brittleness: tiny last-bit changes (ULP-level) alter many lines.
- Platform variance risk: extended formats and `ibm128` can legitimately differ from binary64/binary128 patterns.
- Exception semantics risk: underflow + `errno` expectations must remain aligned with glibc policy.
- Chunk is partial; final line is truncated in this view, so any parser/analysis must tolerate boundary cuts.

### Study notes
- Read by **families** (`max`, `-max`, sign of `x`, sign/magnitude of `n`) rather than line-by-line.
- For debugging, compare first on:
  - rounding-mode deltas (downward vs upward),
  - format deltas (binary64 vs intel96/binary128),
  - exception tags (`underflow`, `errno-erange-ok`).
- Negative-argument cases with odd `n` and very large `|n|` are heavily represented here and are key edge-behavior checks.
