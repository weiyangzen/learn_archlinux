### CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-cosh` (bytes 262144–404076)

**Purpose**
- Generated oracle/output dataset for `cosh` libm tests, not algorithm code.
- Encodes expected numeric result plus FP exception/errno expectations per type and rounding mode.

**Important symbols / configuration visible in this chunk**
- Test line structure: `= cosh <rounding> <format> <input> : <expected> : <status-flags>`.
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Result/status markers: `plus_infty`, `inexact-ok`, `overflow`, `errno-erange`, `errno-erange-ok`.
- Platform expectation override appears repeatedly: `xfail:ibm128-libgcc`.

**Dependencies implied**
- Depends on runtime support for rounding-mode control and exception behavior (fenv/errno semantics).
- Depends on architecture-specific long-double formats (notably `intel96`, `m68k96`, `ibm128`).
- Depends on test harness/parser that can read this textual oracle format.

**Integration role**
- Acts as expected-output input for glibc/libm regression tests of `cosh`.
- Validates both value correctness and side effects (overflow + `ERANGE`) across architectures/ABIs.
- Boundary-focused entries (near max finite and overflow transitions) help catch rounding/threshold regressions.

**Risks / maintenance concerns**
- `ibm128` has known expected failures (`xfail:ibm128-libgcc`), which can mask real regressions if toolchain behavior changes.
- Large generated blocks include repeated patterns/inputs; hard to audit manually and easy to overlook drift.
- Tight threshold cases are brittle across implementation/toolchain changes, especially around overflow boundaries.

**Study notes**
- This chunk is heavily concentrated on overflow-edge behavior (`~0x2.c5d37...p+12`) and rounding-direction differences.
- Even-function property is indirectly checked via many negative inputs mirroring positive magnitudes.
- For non-overflow ranges, only last-bit changes across rounding modes; for threshold cases, `tonearest/upward` often go `plus_infty` while `downward/towardzero` keep max-finite + `errno-erange-ok`.
- Chunk starts/ends mid-stream, so it should be read as continuation data, not a complete standalone test spec.
