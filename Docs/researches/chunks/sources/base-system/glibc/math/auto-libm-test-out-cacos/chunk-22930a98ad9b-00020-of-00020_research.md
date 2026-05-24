## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-cacos` (chunk-00020/00020)

**Purpose**
- This chunk is generated **expected-output data** for glibc `libm` tests of complex arc-cosine (`cacos`), not implementation code.
- It encodes reference results for many edge inputs and floating-point environments, used to verify numerical correctness and exception behavior.

**Important symbols / configuration visible in this chunk**
- Test key format: `cacos <real> <imag>` followed by per-mode expectations.
- Per-line qualifiers include:
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status tags: `inexact-ok`, `underflow`, `errno-erange-ok`.
- Numeric expectations are hex floating literals for deterministic bit-level comparison.

**Dependencies and assumptions**
- Depends on glibc’s libm test harness/parser that understands this textual oracle format.
- Depends on target-specific floating formats (`intel96`, `m68k96`, `ibm128`) and active IEEE-754 rounding mode control.
- Implies coupling to `fenv` behavior and errno policy in underflow cases.

**Integration role**
- Serves as a regression oracle for `cacos` across architectures and precisions.
- Validates both value correctness and side effects (inexact/underflow/errno), especially near difficult boundaries.

**Risks / fragility**
- Highly brittle to tiny algorithmic/constant changes: 1-ulp shifts can flip expected lines.
- Cross-platform variance risk is high for extended/IBM formats and subnormal handling.
- Large generated file size makes manual review difficult; accidental stale baselines are easy.
- Because this is a chunk-only view, generator metadata and neighboring section boundaries are not visible here.

**Study notes from this chunk**
- Heavy focus on edge cases:
  - Signed zeros (`0.0`, `-0.0`) and sign propagation in imaginary outputs.
  - Inputs near branch-sensitive regions (around `±1`, very small real/imag parts).
  - Subnormal/tiny magnitudes (`0x1p-112`, `0x8p-152`, `0x4p-1076`, `0xf.8p-16388`) with explicit underflow expectations.
  - Mixed finite complex points (e.g., `0.75+1.25i`, `-2-3i`) to cover general-domain behavior.
- Pattern confirms expected monotonic rounding differences between modes and format-specific last-bit divergence.
