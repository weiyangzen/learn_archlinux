### Chunk Notes: `sources/base-system/glibc/math/auto-libm-test-out-lgamma` (chunk-4baa15306b62-00008-of-00009)

- **Purpose:** This chunk is generated reference output for `lgamma` tests in glibc `libm`, not implementation code. It records expected correctly-rounded results across FP formats and rounding modes.
- **Observed scope in this chunk:** Dense coverage of **negative arguments** roughly from about `-0xb...` through around `-0x1.8p+4` (near `-24`), especially values very close to integers/poles where `lgamma` is numerically sensitive.
- **Important symbols/fields:**
  - `lgamma <input>` starts a test group for one high-precision source input.
  - `= lgamma <rounding> <format> <input> : <expected> <sign> : inexact-ok`
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - The integer after expected value is the gamma sign channel (`signgam`, frequently `1` or `-1` here).
  - `inexact-ok` marks expected inexact exception behavior.
- **Configuration/dependency signals:** Data depends on libc math test infrastructure, current floating-point rounding mode handling, target FP ABI/encoding (notably distinct `intel96`/`m68k96`/`ibm128` behavior), and hex-float parser/formatter stability.
- **Integration role:** Acts as oracle data for automated `lgamma` conformance/regression tests; the harness compares runtime results against these per-format/per-rounding expectations.
- **Risks:** Very brittle to tiny algorithm/constant changes, FP environment misconfiguration, or architecture-specific long-double differences. Near poles, single-bit rounding/sign differences can cause large apparent diffs and flaky cross-platform results.
- **Study notes:** Read each group as a local neighborhood scan around a singular point; compare adjacent inputs and rounding-mode rows to understand boundary behavior. For investigation, prioritize mismatches where only one format or one rounding mode diverges, since that often isolates ABI vs algorithm issues.
