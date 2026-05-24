## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-narrow-div` (chunk-3df906acbc47-00009-of-00013)

### Purpose
This chunk is generated test output for `div` in glibc/libm “narrow” math tests, not implementation code.  
It records expected outcomes across floating-point formats, rounding modes, and edge-case magnitudes (especially subnormals/underflow boundaries).

### Important symbols / configuration observed
- Operation tags: `= div downward|tonearest|towardzero|upward`
- Format tags: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Case descriptor: `arg_fmt(...)` tuples (likely precision/exponent-layout descriptors; inferred from context)
- Outcome flags:
  - `inexact`
  - `underflow`
  - `errno-erange` / `errno-erange-ok`
  - `xfail:ibm128-libgcc`
  - occasional duplicated `xfail:ibm128-libgcc` markers
- Scenario headers seen:
  - `div min_subnorm -max xfail-rounding:ibm128-libgcc`
  - `div -min_subnorm max xfail-rounding:ibm128-libgcc`

### Dependencies
- glibc math test harness output format
- libgcc behavior for `ibm128` (many expected-failure annotations)
- architecture-specific long-double formats (`intel96`, `m68k96`) and IEEE formats

### Integration role
This file acts as a reference oracle for regression testing: it encodes expected numeric result + FP exception/errno behavior per mode/format.  
CI/test runners compare runtime results against these lines, while honoring `xfail` expectations.

### Risks / caveats
- Heavy `xfail:ibm128-libgcc` reliance can mask real regressions on IBM128 paths.
- Underflow/`errno` behavior is highly environment-sensitive; toolchain/runtime differences may cause noise.
- Output is extremely repetitive and machine-generated; manual edits are error-prone.
- Chunk is partial (starts/ends mid-stream), so case grouping/completeness must be validated against neighboring chunks.

### Study notes
- Strong sign-symmetry patterns: positive and negative tiny numerators against huge denominators mirror except sign and directed-rounding effects.
- Directed rounding near zero (`upward`/`downward`) frequently flips between signed zero and minimal subnormal expected outputs (`...-ok`).
- For IBM128, many cases are marked expected-fail even when other formats have concrete non-xfail expectations; this is a key portability hotspot.
