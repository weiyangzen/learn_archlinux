# Research: sources/base-system/glibc/math/auto-libm-test-out-rsqrt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-rsqrt`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-rsqrt/chunk-3a041e421011-00001-of-00002_research.md` |
| 2 | 262144-308651 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-rsqrt/chunk-3a041e421011-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-3a041e421011-00001-of-00002`

### CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-rsqrt` (bytes 0–262144)

**Purpose**
- This is an auto-generated expected-results dataset for `rsqrt` (`1/sqrt(x)`) validation in glibc’s libm tests.
- It captures reference outputs plus IEEE-754 status behavior (notably `inexact`) across types and rounding modes.

**Important symbols/configuration in the chunk**
- Case headers: `rsqrt <input>` and named suites like `rsqrt max`, `rsqrt min`, `rsqrt min_subnorm`.
- Result rows follow a stable schema:  
  `= rsqrt <rounding-mode> <fp-format> <input> : <result> : <exception-flags>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Inputs include:
  - Exact/simple values (`4`, `2`, `0.25`, `0.75`, `1` neighborhood).
  - Near-max finite values and near-min/subnormal values.
  - Dense boundary sweeps around representational edges.

**Dependencies**
- Depends on glibc/libm test harness parsers that understand this textual grammar.
- Depends on architecture-specific floating-point formats/ABIs (x87-like 80-bit, IBM long double variants, quad formats).

**Integration role**
- Acts as oracle data for regression checks of `rsqrt` correctness and rounding conformance.
- Cross-platform guardrail: same mathematical case validated under multiple floating formats and rounding modes.

**Risks**
- Very high brittleness to formatting/parser drift (this file is effectively machine-readable text).
- Platform/long-double variant mismatches can cause false failures if expectations are used on incompatible targets.
- Large repeated blocks make manual review hard; accidental edits are difficult to detect semantically.

**Study notes**
- Treat this as generated artifact, not hand-maintained logic.
- When debugging failures, first compare:
  1. Rounding mode used by runtime/test harness.
  2. Active long-double format (`intel96`/`m68k96`/`ibm128`/`binary128`).
  3. Exception flag expectations (`inexact` vs exact cases).
- Boundary patterns here are especially useful for understanding ulp-direction differences between `downward` and `upward` results.

### Chunk 2: `chunk-3a041e421011-00002-of-00002`

## `sources/base-system/glibc/math/auto-libm-test-out-rsqrt` (chunk `3a041e421011-00002-of-00002`)

- **Purpose**
  - Golden-output data for `rsqrt` libm tests, covering expected results across rounding modes and floating-point formats.
  - This chunk is focused on extreme-magnitude inputs (very small and very large exponents), boundary-adjacent values, and precision/rounding stress cases.

- **Important symbols / structure**
  - `rsqrt <hex-float>` starts a test input block.
  - `= rsqrt <roundmode> <type> <input> : <expected> : <flags>` records one expected evaluation.
  - Rounding modes present: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats/ABIs present: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Exception field commonly shows `inexact`; blank trailing field indicates exact result (no listed exception).

- **Dependencies**
  - Depends on libm test harness/parser expecting this exact line grammar and hex-float notation.
  - Depends on architecture-specific long-double representations (`intel96`, `m68k96`, `ibm128`) and IEEE-style rounding behavior.
  - Depends on floating-point environment handling of rounding mode and exception flags.

- **Integration role**
  - Serves as reference oracle data for regression tests validating `rsqrt` correctness/rounding across targets.
  - Cross-format comparisons in one block help catch ABI-specific or precision-specific regressions.
  - Critical for edge behavior near underflow/overflow-adjacent ranges and representability boundaries.

- **Risks / maintenance concerns**
  - High brittleness: tiny output-ulp differences or formatting changes can fail tests.
  - Platform variance risk is explicit; expected values differ by format and mode, so harness configuration must match target ABI.
  - Large repetitive data increases review difficulty and accidental edit risk.
  - Extreme-value coercions (same canonical low-precision inputs repeated, e.g., `0x8p-152`, `0x4p-1076`) can be misread without type-context awareness.

- **Study notes**
  - Many cases probe values just above/below exact boundaries, showing predictable `upward` vs `downward` last-bit differences.
  - Exact-result anchors appear at power-of-two-style cases (for example `0x4p-64 -> 0x8p+28`, `0x4p-1076 -> 0x2p+536`).
  - Repeated blocks for huge/small source literals demonstrate narrowing/quantization effects by destination format before `rsqrt` evaluation.
  - `binary128`/`ibm128` lines are especially useful for debugging last-ulp rounding decisions in high precision.
