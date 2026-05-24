## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-sqrt` (bytes 0–262144, partial file)

### Purpose
This chunk is a golden-output table for `sqrt` tests. It enumerates expected results across rounding modes and floating-point formats, including whether exceptions like `inexact` should be raised.

### Important Symbols / Configuration Seen
- Operation header lines: `sqrt <input>`
- Per-case expectation lines follow schema:
  - `= sqrt <rounding> <format> <input> : <expected-output> : <flags>`
- Rounding modes covered:
  - `downward`, `tonearest`, `towardzero`, `upward`
- Formats covered:
  - `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Flags observed in this chunk:
  - mostly empty (exact), or `inexact`

### Dependencies
- Depends on a strict parser/runner that understands this exact textual format.
- Depends on target support for multiple FP formats and IEEE-style rounding/exception behavior.

### Integration Role
- Serves as architecture-sensitive expected-output data for libm `sqrt` validation.
- Encodes cross-format correctness, rounding-direction behavior, and exception expectations in one place.
- Used to catch regressions in boundary behavior (max finite, near-subnormal, tiny values, and non-perfect squares).

### Risks / Fragility
- Highly brittle to formatting changes; even small textual drift can break comparisons.
- Manual edits are error-prone due to density and repeated near-ULP-sensitive values.
- Platform differences around extended formats (`intel96`, `m68k96`, `ibm128`) can produce hard-to-diagnose failures.
- This is only chunk 1/2 and ends mid-record (`= sqrt to...`), so domain coverage is incomplete in this view.

### Study Notes
- Signed zero behavior is explicitly tested: `sqrt -0` preserves `-0`.
- Perfect-square inputs (`4`, `2209`, etc.) are exact across modes/formats.
- Irrational cases (`sqrt 2`, `sqrt 0.75`, many random hex inputs) show expected 1-ULP directional differences between rounding modes.
- Large-value and tiny/subnormal-edge regions are heavily sampled, including values near:
  - max finite range (`0x1.ffffffff...p+1023`)
  - min-normal/subnormal transitions (`...p-1022`, `...p-1024`)
- Repeated clusters around very close inputs suggest deliberate adjacency testing for rounding boundaries.
