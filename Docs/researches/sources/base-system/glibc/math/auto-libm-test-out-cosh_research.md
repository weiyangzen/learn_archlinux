# Research: sources/base-system/glibc/math/auto-libm-test-out-cosh

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-cosh`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cosh/chunk-c0c3ce23b225-00001-of-00002_research.md` |
| 2 | 262144-404076 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-cosh/chunk-c0c3ce23b225-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-c0c3ce23b225-00001-of-00002`

### `sources/base-system/glibc/math/auto-libm-test-out-cosh` (CHUNK `00001/00002`)

**Purpose**
- Auto-generated expected-results dataset for `cosh` in glibc/libm tests.
- Encodes per-input, per-rounding-mode, per-floating-format reference outputs and expected status flags.

**Important symbols / configuration observed**
- Function under test: `cosh`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Float formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status/annotations: `inexact-ok`, `overflow`, `errno-erange`, `errno-erange-ok`, `plus_infty`, `xfail:ibm128-libgcc`, `xfail-rounding:ibm128-libgcc`.
- Inputs include literals and symbolic boundary cases: `0`, `-0`, `max`, `-max`, `min`, `-min`, `min_subnorm`, `-min_subnorm`, plus many threshold hex values.

**Dependencies**
- glibc math test harness that can parse this output grammar.
- IEEE-754 rounding control (`fenv`) and errno behavior checks.
- Multi-format floating support (especially platform-dependent `intel96`, `m68k96`, `ibm128`).
- Toolchain/libgcc behavior (explicit known expected failures for `ibm128-libgcc`).

**Integration role**
- Acts as an oracle file for regression testing `cosh` correctness and exception behavior across architectures/ABIs.
- Verifies not just numeric values, but rounding-direction sensitivity and overflow/errno semantics.

**Risks / fragility**
- Highly platform/toolchain sensitive; `xfail` markers indicate known non-portable behavior zones.
- Boundary-value tests near overflow cutoffs are brittle and can change with implementation or compiler/runtime details.
- Duplicate/near-duplicate threshold cases suggest high maintenance overhead if generation logic changes.
- This chunk ends mid-record, so full case coverage and file terminator checks require chunk `00002/00002`.

**Study notes**
- Strong symmetry coverage: many `x` and `-x` pairs confirm `cosh(-x) == cosh(x)` under all rounding modes.
- Near-zero behavior is explicit: most modes return exactly `1`, while upward rounding often bumps by 1 ULP.
- Overflow transition regions are densely sampled (notably around `0x2.c679...p+8` and `0x2.c5d377...p+12`), useful for pinpointing threshold logic in implementations.
- `ibm128` expectations are heavily guarded with `xfail`, marking a key portability hotspot.

### Chunk 2: `chunk-c0c3ce23b225-00002-of-00002`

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
