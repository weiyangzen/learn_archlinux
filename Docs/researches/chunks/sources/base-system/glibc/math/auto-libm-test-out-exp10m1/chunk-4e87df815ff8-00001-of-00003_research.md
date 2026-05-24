## `sources/base-system/glibc/math/auto-libm-test-out-exp10m1` (CHUNK 1/3)

- **Purpose**
  - Auto-generated expected-output oracle for glibc `libm` tests of `exp10m1(x)` (`10^x - 1`).
  - Records per-case expected result bits plus FP exception/errno expectations across rounding modes and FP formats.

- **Important symbols / config encoded in output**
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status tags: `inexact-ok`, `overflow`, `underflow`, `errno-erange`, `errno-erange-ok`, `plus_infty`.
  - Known expected failure marker: `xfail:ibm128-libgcc` (notably on some overflow-edge cases).

- **Dependencies (implied by this artifact)**
  - glibc libm test harness and generator pipeline that emits these golden lines.
  - Platform FP environment (`fenv`) behavior and long-double format implementation.
  - `libgcc` interaction for some `ibm128` cases (explicitly called out by `xfail`).

- **Integration role**
  - Acts as a regression baseline: implementation output must match by rounding mode, type format, and exception semantics.
  - Validates not just numeric magnitude but edge-behavior contracts (signed zero, saturation vs infinity, errno behavior).

- **Observed behavioral coverage in this chunk**
  - Core identities: `exp10m1(0)=+0`, `exp10m1(-0)=-0`.
  - Large positive domain: overflow thresholds and mode-dependent finite-max vs `+inf`.
  - Large negative domain: asymptote to `-1` with rounding-dependent last-bit differences.
  - Tiny/subnormal inputs: linearized regime and explicit underflow expectations.
  - Stress constants: many hard-to-round hexadecimal inputs around boundaries (`max`, `min`, `min_subnorm`, extreme exponents).

- **Risks / review focus**
  - Golden-output brittleness across architectures/toolchains, especially `ibm128` and extended-precision formats.
  - `xfail` entries can hide real regressions if not periodically revalidated.
  - Very large, repetitive data increases maintenance/review error risk.
  - Chunk is partial/truncated (ends mid-record), so full-case completeness must be checked against other chunks.

- **Study notes**
  - Read this as a **specification by examples** for IEEE-754 + errno behavior, not just value testing.
  - Most valuable cases to study first: overflow boundaries near transition from max finite to infinity, subnormal underflow transitions, and signed-zero preservation.

