# Research: sources/base-system/glibc/math/auto-libm-test-out-tanh

Source group: `group-002453-5adeed9e199b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/glibc/math/auto-libm-test-out-tanh`

- **Purpose**: Auto-generated reference/output data for `libm` `tanh` conformance tests in glibc. It records expected results across many inputs, FP formats, and rounding modes.
- **What it contains**: Lines of the form `= tanh <rounding> <format> <input> : <expected> : <flags>`, grouped by test input (`0`, `-0`, finite values, very small/large values, `max`, `min`, `min_subnorm`, etc.).
- **Important symbols/configuration markers**:
- `downward`, `tonearest`, `towardzero`, `upward` (IEEE-754 rounding modes).
- `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128` (target FP formats/ABIs).
- Status tags: `inexact-ok`, `underflow`, `underflow-ok`, `errno-erange-ok`, and expected failures like `xfail:ibm128-libgcc`.
- **Dependencies implied**:
- glibc `libm` test harness and generated test framework (`auto-libm-test-*` pipeline).
- Correct `fenv` behavior for runtime rounding-mode control.
- Target-specific long-double/quad implementations (including libgcc-backed `ibm128` paths).
- **Integration role**: Acts as a golden baseline for regression testing `tanh`; CI/test runs compare live results against this file to detect numerical or exception/errno behavior drift per architecture/format.
- **Key behavioral patterns visible**:
- Odd symmetry preserved (`tanh(-x)` mirrors `tanh(x)` with sign inversion, including signed zero).
- Saturation toward `±1` for large magnitudes, with rounding-mode-dependent last-bit differences.
- Near-zero region behaves approximately linear (`tanh(x)≈x`) with inexact/underflow signaling differences by format/range.
- **Risks / maintenance concerns**:
- Highly platform-sensitive; incorrect assumptions about format/backend can cause noisy failures.
- `xfail` entries can mask real regressions if not periodically revalidated.
- Very large generated file is hard to review manually; accidental edits are difficult to detect semantically.
- **Study notes**:
- When debugging failures, first match on `(input, format, rounding mode)` and then check flags (`underflow`, `errno`), not just numeric value.
- Pay special attention to boundary/subnormal cases (`0x4p-1076`, `0x4p-16496`, etc.) where behavior legitimately differs across formats/backends.

