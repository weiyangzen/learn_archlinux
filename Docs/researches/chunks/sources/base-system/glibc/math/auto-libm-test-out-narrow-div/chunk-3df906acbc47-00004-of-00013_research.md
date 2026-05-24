## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-narrow-div` (chunk-3df906acbc47-00004-of-00013)

### Purpose
This chunk is generated **expected-output data** for `libm` division (`div`) narrow tests, not algorithmic source code. It records per-case expected results across float formats, rounding modes, exceptions, and known failures.

### Important symbols / configuration seen
- Operations and modes: `div`, `downward`, `tonearest`, `towardzero`, `upward`.
- Format tags: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Case encoding: `arg_fmt(...)` plus hex float literals (including extreme exponents and subnormals).
- Flags/outcomes: `inexact`, `underflow`, `overflow`, `errno-erange`, `errno-erange-ok`.
- Special results: `plus_infty`, `minus_infty`, signed zero, `min_subnorm` scenarios.
- Expected-failure annotations: repeated `xfail:ibm128-libgcc` (and `xfail-rounding` context in section labels).

### Dependencies
- Depends on glibc math test generation/comparison tooling that emits this canonical text format.
- Depends on target floating-point ABI/runtime behavior per format and rounding mode.
- Depends on toolchain/libgcc behavior for IBM long-double paths (explicitly marked via `xfail`).

### Integration role
- Acts as a **golden reference** in repository-wide math regression testing.
- Encodes cross-architecture/format conformance expectations, including where behavior is intentionally tolerated as failing (`xfail`) to keep CI signal useful.

### Risks
- Heavy `xfail:ibm128-libgcc` coverage can mask real regressions if not periodically revalidated.
- Expected-output files are brittle to formatting/toolchain drift; small generator changes can cause very large diffs.
- Rounding/errno expectations are subtle; incorrect interpretation of `errno-erange-ok` vs `errno-erange` can create false positives/negatives.

### Study notes
- This chunk focuses on boundary behavior: subnormal divisions, sign combinations, and overflow/underflow edges.
- Rounding-mode effects are explicit: e.g., same operands can produce `0`, min subnormal, max finite, or infinities depending on mode.
- Useful review pattern: track one operand pair across all formats/modes to spot architecture-specific divergences and intended `xfail` islands.
