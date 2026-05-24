# Research: sources/base-system/glibc/math/auto-libm-test-out-erf

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-erf`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-erf/chunk-dcb97a2143a2-00001-of-00002_research.md` |
| 2 | 262144-262551 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-erf/chunk-dcb97a2143a2-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-dcb97a2143a2-00001-of-00002`

## `sources/base-system/glibc/math/auto-libm-test-out-erf` (chunk 1/2)

### Purpose
Golden-output dataset for glibc’s `erf` libm tests. It records expected results across rounding modes and floating-point formats, including flags/errno expectations.

### Important Symbols / Configuration
- Operation markers: `erf <input>`, then per-mode expectations.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status annotations:
  - `inexact-ok`
  - `underflow` / `underflow-ok`
  - `errno-erange-ok`
- Special inputs covered heavily: `0`, `-0`, `min`, `max`, `min_subnorm`, very large magnitudes, very tiny/subnormal values, and dense boundary probes around underflow/rounding transitions.

### Dependencies
- glibc `libm` `erf` implementation.
- auto-libm test generator / harness that emits per-arch, per-rounding expected outputs.
- floating-point environment and errno handling semantics (`fenv`, underflow, inexact, ERANGE behavior).

### Integration Role
Acts as a reference oracle for regression and conformance testing. CI/test runs compare computed `erf` behavior against these architecture- and rounding-specific expectations.

### Risks
- Highly brittle text baseline: small algorithm or rounding changes can cause massive diff noise.
- Architecture-specific long-double variants (`intel96`, `m68k96`, `ibm128`) increase maintenance complexity.
- Underflow/errno expectations are platform/toolchain-sensitive; easy source of false regressions.
- This chunk is truncated mid-record (`= erf downward ibm...`), so full-file conclusions must wait for chunk 2.

### Study Notes
- Confirms key math properties:
  - Oddness and signed-zero preservation (`erf(-0) = -0`).
  - Near-zero linear behavior with slope `2/sqrt(pi)` (seen as `0x1.20dd75...` scaling in tiny-input outputs).
  - Saturation toward `±1` for large `|x|`, with rounding-mode-dependent last-bit behavior.
- Valuable for understanding where underflow starts per format and how rounding direction changes ULP-level outcomes around boundaries.

### Chunk 2: `chunk-dcb97a2143a2-00002-of-00002`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-erf` (`chunk-dcb97a2143a2-00002-of-00002`)

### Purpose
This chunk appears to be **auto-generated expected-output data** for `erf` tests in glibc/libm, specifically validating behavior for a tiny negative input near subnormal range.

### Important symbols / configuration seen
- Function under test: `erf`
- Floating format: `ibm128`
- Rounding modes:
  - `tonearest`
  - `towardzero`
  - `upward`
- Input:
  - `-0x3.8b7f12369ded4p-1024`
- Expected outputs vary by rounding mode:
  - `tonearest`: `-0x4p-1024`
  - `towardzero` / `upward`: `-0x3.ffffffffffffcp-1024`
- Expected status markers:
  - `inexact-ok`
  - `underflow`
  - `errno-erange-ok`

### Dependencies
- Depends on glibc math test harness interpretation of these records.
- Depends on IEEE/implementation rounding-mode control and exception behavior.
- Depends on `errno` handling conventions (`ERANGE`) for underflow paths.

### Integration role
This data drives regression checks ensuring `erf` returns correct bit-level results and flags under multiple rounding modes for `ibm128`, helping guarantee numerics consistency across builds/architectures.

### Risks / edge cases
- `ibm128`-specific expectations may differ from other long-double ABIs; portability assumptions are risky.
- Tiny-value boundaries are sensitive to rounding and underflow signaling; minor backend/FPU differences can cause test mismatches.
- `errno` behavior can be libc-policy-sensitive; harness tolerances (`errno-erange-ok`) are important.

### Study notes
- This is not algorithm source; it is expected-output truth data.
- The key learning target is how glibc encodes per-rounding expected results and exception expectations for subnormal-adjacent inputs.
- Compare nearby chunks/entries to map full rounding-mode matrix and confirm whether `downward` is covered elsewhere.
