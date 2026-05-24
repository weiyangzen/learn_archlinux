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
