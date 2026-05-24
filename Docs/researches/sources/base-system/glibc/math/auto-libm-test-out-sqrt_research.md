# Research: sources/base-system/glibc/math/auto-libm-test-out-sqrt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-sqrt`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-sqrt/chunk-defdf130b186-00001-of-00002_research.md` |
| 2 | 262144-285418 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-sqrt/chunk-defdf130b186-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-defdf130b186-00001-of-00002`

## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-sqrt` (bytes 0–262144, partial file)

### Purpose
This chunk is a golden-output table for `sqrt` tests. It enumerates expected results across rounding modes and floating-point formats, including whether exceptions like `inexact` should be raised.

### Important Symbols / Configuration Seen
- Operation header lines: `sqrt <input>`
- Per-case expectation lines follow schema:
  - `= sqrt <rounding> <format> <input> : <expected-output> : <flags>`
- Rounding modes covered:
  - `downward`, `tonearest`, `towardzero`, `upward`
- Formats covered:
  - `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Flags observed in this chunk:
  - mostly empty (exact), or `inexact`

### Dependencies
- Depends on a strict parser/runner that understands this exact textual format.
- Depends on target support for multiple FP formats and IEEE-style rounding/exception behavior.

### Integration Role
- Serves as architecture-sensitive expected-output data for libm `sqrt` validation.
- Encodes cross-format correctness, rounding-direction behavior, and exception expectations in one place.
- Used to catch regressions in boundary behavior (max finite, near-subnormal, tiny values, and non-perfect squares).

### Risks / Fragility
- Highly brittle to formatting changes; even small textual drift can break comparisons.
- Manual edits are error-prone due to density and repeated near-ULP-sensitive values.
- Platform differences around extended formats (`intel96`, `m68k96`, `ibm128`) can produce hard-to-diagnose failures.
- This is only chunk 1/2 and ends mid-record (`= sqrt to...`), so domain coverage is incomplete in this view.

### Study Notes
- Signed zero behavior is explicitly tested: `sqrt -0` preserves `-0`.
- Perfect-square inputs (`4`, `2209`, etc.) are exact across modes/formats.
- Irrational cases (`sqrt 2`, `sqrt 0.75`, many random hex inputs) show expected 1-ULP directional differences between rounding modes.
- Large-value and tiny/subnormal-edge regions are heavily sampled, including values near:
  - max finite range (`0x1.ffffffff...p+1023`)
  - min-normal/subnormal transitions (`...p-1022`, `...p-1024`)
- Repeated clusters around very close inputs suggest deliberate adjacency testing for rounding boundaries.

### Chunk 2: `chunk-defdf130b186-00002-of-00002`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-sqrt` (chunk `00002/00002`)

### Purpose
This chunk is generated `sqrt` conformance output for glibc/libm tests, recording expected results across floating-point formats and rounding modes. It serves as a golden-output artifact for regression detection, not hand-written implementation logic.

### Important Symbols / Configuration Visible in Chunk
- Operation key: `sqrt`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Output shape:  
  `= sqrt <rounding> <format> <input> : <expected_output> : <exceptions>`
- Exception marker seen: `inexact` (empty trailing field implies exact/no flagged exception in this output format)

### Dependencies
- Depends on libm test generation machinery and target-specific floating-point definitions (especially long-double variants: `intel96`, `m68k96`, `ibm128`).
- Depends on IEEE-754 rounding-mode behavior and exception semantics being stable across toolchains/architectures used to generate baselines.

### Integration Role
- Acts as an oracle file consumed by glibc math test comparison flow.
- Covers edge-value classes used by CI/regression:
  - near 1 (`0x1...`)
  - just below 1 (`0x1.fffffffffffffp-1`)
  - `max`, `min`, `min_subnorm`
  - extreme exponent ranges for extended/quad formats
- Verifies both numerical result and rounding-direction sensitivity per format.

### Risks / Fragility
- High architecture sensitivity: expected outputs differ by format and long-double ABI; wrong baseline selection can cause false failures.
- Regeneration drift risk when compiler/FPU behavior changes slightly (especially at subnormal and boundary rounding cases).
- Easy to misread as source logic; editing manually could desynchronize from generator truth.
- Partial-chunk context risk: this chunk starts mid-stream, so no local metadata/header is visible here.

### Study Notes
- Many values are exact for `sqrt(1)`-style powers (`0x4p-... -> 0x2p-...`), while nearby values trigger `inexact`.
- Upward rounding often bumps to the next representable value, including threshold-crossing cases (for example, results rounding up to `0x1p+0` or `0x1p+8192`).
- Cross-format differences are pronounced in least-significant digits, especially between `binary128` and `ibm128`.
- Boundary tests around max/min/subnormal ranges are the core signal in this chunk; they validate exponent-halving and correct rounding at extreme scales.
