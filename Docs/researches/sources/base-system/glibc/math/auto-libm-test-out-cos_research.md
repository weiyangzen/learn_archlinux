# Research: sources/base-system/glibc/math/auto-libm-test-out-cos

Source group: `group-002440-fdd5f091c935`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/base-system/glibc/math/auto-libm-test-out-cos](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/math/auto-libm-test-out-cos)

- **Purpose**: Auto-generated expected-results dataset for `glibc` `libm` cosine tests. It records reference outputs of `cos` across many inputs, floating formats, and rounding modes.
- **Important symbols/configuration**:
  - Case header format: `cos <input-label-or-literal>`.
  - Result line format: `= cos <rounding> <fp-format> <input-hex> : <output-hex> : inexact-ok`.
  - Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status marker heavily used: `inexact-ok` (inexact allowed/expected for many cases).
- **Dependencies**: Tied to glibc math test harness behavior, IEEE-754 rounding control (`fenv`), and target-specific floating ABI/`long double` formats.
- **Integration role**: Acts as a golden-output oracle for regression testing of `cos` implementation accuracy, rounding correctness, and cross-format consistency.
- **Risks / fragility**:
  - Highly sensitive to argument-reduction changes, polynomial/table updates, and target FP semantics.
  - Platform variation risk is explicit (`intel96`/`m68k96`/`ibm128` lines differ in last bits).
  - Text format stability matters; parser/normalization changes can break comparisons even with numerically equivalent behavior.
- **Study notes**:
  - Strong boundary stress around `pi/3`, `2pi/3`, `pi/2`, including nearby representable neighbors to check directed-rounding ULP behavior.
  - Very large-magnitude inputs (`1e22`, `0x1p1023`, `0x1p16383`, max values) are included to stress argument reduction.
  - Very small/denormal/min-subnorm inputs confirm `cos(x) -> 1` behavior with mode-dependent rounding (`downward`/`towardzero` often just below `1`, `tonearest`/`upward` often at `1`).
  - Symmetry checks are present (`x` vs `-x`) and generally show expected cosine evenness across formats.

