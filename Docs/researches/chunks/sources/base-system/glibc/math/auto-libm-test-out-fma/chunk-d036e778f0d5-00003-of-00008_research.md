## `sources/base-system/glibc/math/auto-libm-test-out-fma` (chunk `00003/00008`)

### Purpose
Generated expected-output data for glibc `fma` conformance tests. This chunk is dominated by extreme-value cases (near max finite values), checking overflow, infinities, inexact behavior, rounding-mode differences, and errno expectations across FP formats.

### Important symbols / configuration seen
- Record pattern:  
  `= fma <rounding> <format> <x> <y> <z> : <expected> : <flags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Result/status tokens:
  - `plus_infty` / `minus_infty`
  - `inexact`, `overflow`
  - `errno-erange`, `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failure path)
- Scenario marker in chunk: `fma max -max min missing-errno`.

### Dependencies
- glibc libm test harness that parses this auto-generated output format.
- Platform/toolchain FP behavior (especially long double variants and `ibm128` via libgcc).
- IEEE-754 rounding/exception semantics and errno policy (`ERANGE`).

### Integration role
Acts as a golden baseline used by automated math tests to detect regressions in `fma` across architectures/ABIs. It encodes both strict expected results and tolerated platform exceptions (`xfail`, `errno-erange-ok`).

### Risks / fragility
- High architecture sensitivity: `intel96`/`m68k96`/`ibm128` differ materially from `binary64/128`.
- Toolchain coupling: many `ibm128-libgcc` expected failures; changes in libgcc/compiler/runtime may invalidate expectations.
- Large generated-file churn can obscure meaningful diffs.
- Easy to misread `errno-erange` vs `errno-erange-ok` semantics when triaging failures.

### Study notes
- Most lines in this chunk are overflow-boundary permutations with tiny addends (`-0x4p-128`, `-0x8p-972`, etc.) to probe tie/rounding and exception handling.
- `tonearest/upward` frequently produce infinities where `downward/towardzero` keep max finite values.
- For analysis/debugging, group failures first by `(format, rounding, flag-set)`; only then inspect operands. This file is data, not implementation logic.
