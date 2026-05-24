# Research: sources/base-system/glibc/math/auto-libm-test-out-cpow

Source group: `group-002441-54dcbef13a3e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/glibc/math/auto-libm-test-out-cpow`

### Purpose
This file is an auto-generated expected-results dataset for `cpow` (complex power) in glibc/libm tests. It records per-case expected real/imaginary outputs across rounding modes and floating-point formats.

### Important symbols/configuration
- `cpow a b c d ...`: test case header, effectively base `(a + bi)` and exponent `(c + di)`.
- `= cpow <rounding> <format> ... : <out_re> <out_im> : <tags>`: concrete expectation row.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Tags:
  - `inexact-ok`: inexact exception is acceptable.
  - `ignore-zero-inf-sign`: signed zero/inf sign differences tolerated.
  - `xfail`: expected failure (known discrepancy).
  - `xfail-rounding`: expected failure tied to rounding-mode behavior.

### Dependencies
- Consumed by glibc’s libm test harness/parsers for auto-libm output files.
- Coupled to floating-point environment behavior (`fenv` rounding modes).
- Coupled to target ABI/long-double formats (notably `intel96`, `ibm128`, etc.).

### Integration role
Acts as the baseline oracle for regression testing `cpow` across architectures and precision formats. It encodes where results should match exactly and where known failures are intentionally tolerated.

### Risks
- Large `xfail` surface can hide new regressions if not periodically revalidated.
- Architecture-specific formats increase maintenance complexity and drift risk.
- Near-branch/periodicity cases (many around `2π` and tiny residual imaginaries) are numerically fragile; tiny implementation changes can flip pass/fail.

### Study notes
- The file is dominated by sensitive edge cases, especially around periodic arguments and near-identity outputs (`~1 + tiny i`).
- Quick sanity anchors exist: `(1+0i)^(0+0i) -> 1`, `(2+0i)^(10+0i) -> 1024`.
- For triage, separate true failures from tolerated differences via tag filtering first (`xfail*`, `ignore-zero-inf-sign`).

