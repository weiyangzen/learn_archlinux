## `sources/base-system/glibc/math/auto-libm-test-out-rootn` (chunk 3/5)

### Purpose
This chunk is golden-output data for glibc `libm` `rootn` tests, not implementation code. It enumerates expected numeric results across floating-point formats, rounding modes, and edge-case inputs.

### Important symbols / configuration visible
- Test subject token: `rootn`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Scenario labels/parameters:
  - `min_subnorm` / `-min_subnorm` sweeps with many exponents (`-1`, `-3`, …, `-0x7fffffffffffffff`, etc.).
  - `max` sweeps (`1`, `2`, `3`, `4`, `5`, `63`, `127`, `255`, `511`, `1023`, `16383`, `0x1000001`).
- Per-case status markers:
  - `inexact-ok`, `overflow`, `errno-erange`, `errno-erange-ok`.
  - Expected infinities: `plus_infty`, `minus_infty`.
  - Known expected failures: `xfail:ibm128-libgcc`.

### Dependencies and integration role
- Depends on IEEE-754 behavior, per-arch long-double formats, and libc/libgcc math backend behavior.
- Used by the glibc math test harness as reference output; test runners compare runtime `rootn` results and exception/errno behavior against these lines.
- Cross-platform CI relies on these architecture-specific expectations to distinguish regressions from known platform quirks.

### Risks / maintenance concerns
- Highly brittle to tiny ULP differences; any algorithm/compiler/backend change can require broad baseline updates.
- Architecture-specific divergences (notably `ibm128` + `xfail`) can hide real regressions if expectations are over-broadened.
- Rounding-mode and errno/overflow semantics are easy to regress and hard to review manually due to file size.
- This is a partial chunk (starts/ends mid-stream), so local consistency should be validated against neighboring chunks before editing.

### Study notes
- Line shape is regular:  
  `= rootn <rounding> <format> <x> <n> : <expected> : <flags>`
- The chunk heavily stresses extreme subnormal/near-overflow domains and very large `n` magnitudes, including sign-sensitive behavior (`plus_infty` vs `minus_infty`) for negative bases with negative exponents.
- Presence of both `errno-erange` and `errno-erange-ok` indicates tests allow platform-dependent errno setting in some overflow paths while still enforcing numeric class/rounding expectations.
