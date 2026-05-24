# Research: sources/base-system/glibc/math/auto-libm-test-out-asinh

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-asinh`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-asinh/chunk-cc3407f2aa0a-00001-of-00002_research.md` |
| 2 | 262144-298358 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-asinh/chunk-cc3407f2aa0a-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-cc3407f2aa0a-00001-of-00002`

## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-asinh` (partial view, chunk 1/2)

### Purpose
This file is an **auto-generated libm conformance output/spec** for `asinh`, listing expected results across rounding modes and floating-point formats. It acts as golden data for regression/accuracy testing, not implementation code.

### Important symbols/configuration in this chunk
- Function under test: `asinh`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status annotations:
  - `inexact-ok`
  - `underflow`, `underflow-ok`
  - `errno-erange-ok`
  - architecture-specific expected failure markers like `xfail:ibm128-libgcc`
- Inputs include:
  - canonical values (`0`, `-0`, `1`, `10`, powers of two)
  - huge/small magnitudes (`0x1p5000`, `0x1p-5000`)
  - boundary/nearby representable values (many adjacent hex literals)

### Dependencies
- Glibc/libm test harness that parses this format and compares computed result + FP exception behavior.
- IEEE-754 behavior and current rounding mode.
- Target-specific floating type support (`long double` variants, `__float128`, IBM double-double behavior, libgcc paths).

### Integration role
This chunk is part of repository-wide baseline math verification for `asinh`. It validates:
- numeric output per format/rounding mode,
- handling of signed zero,
- underflow/inexact/errno behavior,
- cross-architecture consistency and known exceptions.

### Risks / maintenance concerns
- Highly platform-sensitive; small toolchain/FPU/libgcc changes can invalidate expected hex outputs.
- `xfail` entries can mask real regressions if not periodically reevaluated.
- File is machine-generated and very large; manual edits are error-prone.
- This is only chunk 1/2 and ends mid-record (`asinh downward intel96 0x4p-1024 : 0`), so full-case continuity must be confirmed in chunk 2.

### Study notes
- Behavior visible in data matches expected math regimes:
  - very small `x`: `asinh(x) ≈ x` with rounding/underflow effects,
  - large `x`: logarithmic growth (results increase slowly with huge input powers),
  - odd symmetry appears covered by positive/negative paired tests.
- The chunk includes many near-tie neighboring inputs, indicating deliberate ULP-boundary stress testing across precisions.

### Chunk 2: `chunk-cc3407f2aa0a-00002-of-00002`

### `sources/base-system/glibc/math/auto-libm-test-out-asinh` (chunk `cc3407f2aa0a-00002-of-00002`)

- **Purpose**
  - Generated conformance data for `asinh` in glibc `libm`: expected outputs across edge magnitudes, signs, floating-point formats, and rounding modes.
  - This chunk is focused on extreme/special ranges: near minimums, subnormals, and very large finite maxima (`min`, `-min`, `min_subnorm`, `-min_subnorm`, `max`, `-max`).

- **Important symbols / configuration encoded in lines**
  - Test dimensions: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP targets: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Acceptance tags: `inexact-ok`, `underflow-ok` / `underflow`, `errno-erange-ok`.
  - Known expected failures: `xfail:ibm128-libgcc` on some tiny `ibm128` cases (notably around `±0x4p-1076`).

- **Dependencies implied by the data**
  - Depends on architecture/libgcc/libm behavior differences for long-double families (`intel96`, `m68k96`, `ibm128`, `binary128`).
  - Depends on IEEE-754 rounding mode control and errno/exception handling semantics used by glibc math tests.

- **Integration role**
  - Acts as a golden-output artifact consumed by glibc’s automated math test harness for `asinh`.
  - Validates that implementation behavior (including rounding-direction-specific last-bit differences and underflow/errno behavior) matches platform-specific expectations.

- **Risks / fragility**
  - High sensitivity to backend/toolchain variation: small ULP-level deltas or exception-policy differences can cause failures.
  - `xfail` entries can mask real regressions if not periodically reevaluated.
  - Mixed use of `underflow` vs `underflow-ok` and rounding-to-zero results (`0x0p+0`) indicates behavior that may differ by target and can be misread without harness context.

- **Study notes**
  - For tiny magnitudes, expected behavior is mostly `asinh(x) ≈ x`, with rounding-dependent truncation toward adjacent representable values or zero.
  - For huge magnitudes, outputs reflect logarithmic growth and show precise per-mode ULP differences.
  - Negative blocks mirror positive blocks with sign inversion and direction-specific rounding effects; useful for checking odd-function consistency under finite-precision rounding.
