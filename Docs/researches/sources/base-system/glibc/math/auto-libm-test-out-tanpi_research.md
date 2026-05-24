# Research: sources/base-system/glibc/math/auto-libm-test-out-tanpi

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-tanpi`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-tanpi/chunk-c101c63cfe0f-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-tanpi/chunk-c101c63cfe0f-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-tanpi/chunk-c101c63cfe0f-00003-of-00004_research.md` |
| 4 | 786432-820759 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-tanpi/chunk-c101c63cfe0f-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-c101c63cfe0f-00001-of-00004`

## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-tanpi` (partial)

- **Purpose**
  - Auto-generated golden output for glibc `tanpi` libm conformance tests.
  - Encodes expected results for many inputs, rounding modes, and floating formats.

- **Important symbols/configuration in this chunk**
  - Test case headers like `tanpi 0`, `tanpi min_subnorm`, `tanpi max xfail-rounding:ibm128-libgcc`.
  - Per-check records in a fixed format:
    - `= tanpi <rounding-mode> <fp-format> <input-hex> : <expected-hex> : <flags>`
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status/metadata flags seen: `inexact-ok`, `underflow`, `errno-erange-ok`, `xfail:ibm128-libgcc`.

- **Dependencies**
  - Depends on libm `tanpi` behavior, IEEE-754 rounding semantics, exception/errno signaling.
  - Depends on target long-double ABI variants (`intel96`, `m68k96`, `ibm128`, `binary128`).
  - Explicit platform/toolchain coupling appears via `xfail:ibm128-libgcc`.

- **Integration role**
  - Acts as an oracle file consumed by the math test harness; runtime outputs are compared against these lines.
  - Captures cross-architecture expectations and known expected-failure carve-outs.

- **Risks**
  - Highly brittle textual baseline: tiny algorithm or constant changes can cause widespread diff noise.
  - Platform-conditioned expectations (`ibm128`/`libgcc`) can mask true regressions if xfail scope is too broad.
  - Correct handling of signed zero and underflow/errno is critical; mismatches can be subtle.
  - This chunk is truncated (`tanpi 1.1` line cut), so conclusions are limited to the visible prefix.

- **Study notes**
  - This file is data, not implementation; no callable symbols are defined here.
  - Near-zero/min-subnormal cases validate linear behavior (`tanpi(x) ≈ πx`) plus underflow signaling rules.
  - Large-magnitude integer-like inputs validate periodic reduction and signed-zero outcomes.
  - Decimal cases (`0.1`..`1.1`) are represented in many neighboring hex encodings to stress rounding boundaries.

### Chunk 2: `chunk-c101c63cfe0f-00002-of-00004`

### `sources/base-system/glibc/math/auto-libm-test-out-tanpi` (CHUNK `chunk-c101c63cfe0f-00002-of-00004`)

- **Purpose**
  - Generated expected-output corpus for `tanpi` math tests in glibc (`tanpi(x) = tan(πx)`), recording per-format/per-rounding reference results and exception expectations.

- **What this chunk contains**
  - A dense sequence of `tanpi` cases around many decimal anchors (`±1.1`, `±1.2`, `±1.3`, `±1.4`, `±0.24`, `±0.49`, `±0.51`, `±0.76`, `±1.24`, `±1.49`), including nearby representable variants.
  - Output lines follow a stable schema:  
    `= tanpi <rounding-mode> <fp-format> <hex-input> : <hex-result> : inexact-ok`.

- **Important symbols/configuration visible**
  - Function under test: `tanpi`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status marker: `inexact-ok` (inexact exception expected/accepted).

- **Dependencies / assumptions**
  - Consumed by glibc libm test harness machinery that parses this canonical text format.
  - Depends on architecture-specific floating-point formats and rounding semantics (notably `long double` variants and 128-bit formats).

- **Integration role**
  - Acts as an oracle file for regression testing `tanpi` correctness and IEEE-754 rounding behavior across supported targets.
  - Encodes platform-specific expected last-bit differences rather than a single universal value.

- **Risks / maintenance concerns**
  - Very high-volume generated data: hard to review manually; easy to miss meaningful changes in diffs.
  - Sensitive to tiny ulp-level differences; toolchain/ABI drift can trigger broad churn.
  - Partial chunk starts/ends mid-stream, so local continuity/context must be reconstructed from adjacent chunks before editing decisions.

- **Study notes**
  - Strong symmetry checks are present (positive/negative input mirrors with sign-adjusted results and rounding-direction effects).
  - Cases cluster around difficult points (near half-integers/periodic boundaries) to stress argument reduction and rounding correctness.
  - Best practice for analysis is diff-by-pattern (mode/format/value neighborhoods) instead of line-by-line inspection.

### Chunk 3: `chunk-c101c63cfe0f-00003-of-00004`

## Chunk Notes: `sources/base-system/glibc/math/auto-libm-test-out-tanpi` (bytes 524288–786432)

### Purpose
This chunk is generated **expected-output data** for `tanpi` (`tan(pi*x)`) in glibc libm tests. It records per-input expected results across floating formats and rounding modes, including known expected failures.

### Important Symbols / Configuration Seen
- Function under test: `tanpi`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Result/status tags:
  - `inexact-ok` (inexact exception acceptable/expected)
  - `xfail-rounding:ibm128-libgcc`
  - `xfail:ibm128-libgcc`
- Test vector style: decimal and hex literals, including huge magnitudes (e.g. around `2^48`, `2^60`, `2^108`) and near-boundary neighbors.

### Dependencies (Visible/Implied by Format)
- Depends on a surrounding libm test runner/parser that understands this line grammar.
- Depends on architecture-specific floating ABI coverage (notably extended precision and IBM long double variants).
- Depends on xfail configuration keyed to `ibm128-libgcc` behavior.

### Integration Role
- Acts as a cross-platform oracle for `tanpi` correctness and rounding behavior.
- Captures tricky argument-reduction regions:
  - moderate values (`1.51`, `1.76`, `100.x`, `1234.56`)
  - very large values near exact integers where `tanpi` should be `±0` or tiny signed zero
  - near-neighbor inputs showing 1-ULP direction differences by rounding mode.
- Positive/negative paired cases validate sign symmetry and signed-zero handling.

### Risks / Fragility
- Extremely brittle to formatting changes; parsers likely require exact token layout.
- Large-input cases are sensitive to argument reduction; small implementation/toolchain differences can flip expected last bits.
- `ibm128-libgcc` xfails indicate known non-portable rounding behavior; can mask real regressions if over-broad.
- Heavy presence of `inexact-ok` means pass/fail may rely on precise exception expectations.

### Study Notes
- Verify in adjacent chunks where these expectations are generated/consumed (to confirm parser semantics and xfail matching rules).
- Pay special attention to:
  - signed zero expectations at huge integer-like inputs
  - xfail scope (`rounding` vs general) for `ibm128-libgcc`
  - consistency of tonearest vs directed rounding in boundary cases.

### Chunk 4: `chunk-c101c63cfe0f-00004-of-00004`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-tanpi` (chunk 4/4)

### Purpose
This chunk is generated **expected-output data** for glibc `tanpi` libm tests (`tan(pi*x)`), not implementation code.  
It records per-case expected results across FP formats and rounding modes, including exception/xfail metadata.

### Important Symbols / Data Conventions
- Case header: `tanpi <input>`
- Result row pattern:  
  `= tanpi <rounding> <fp-format> <input> : <expected> : <tags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats seen: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status tags:
  - `inexact-ok` (inexact exception expected/acceptable)
  - `xfail:ibm128-libgcc` (known expected failure tied to ibm128/libgcc path)

### Dependencies
- glibc libm test harness that consumes `auto-libm-test-out-*` baselines.
- Toolchain/runtime FP behavior (notably `libgcc` for `ibm128`).
- Platform-specific long-double variants (`intel96`, `m68k96`) and IEEE rounding-mode support.

### Integration Role
- Acts as a regression oracle for `tanpi` correctness and rounding behavior.
- Verifies cross-format consistency, signed zero behavior (`-0x0p+0` appears), and near-boundary rounding outcomes.
- Encodes known portability gaps via `xfail` rather than hard failures.

### Risks / Fragility
- Highly sensitive to compiler/libgcc/arch FP differences; minor toolchain shifts can churn baselines.
- `xfail:ibm128-libgcc` entries indicate unresolved compatibility debt that can mask real regressions in that lane.
- Large-magnitude and near-critical inputs (e.g., around `...p+108`, dense neighboring hex values) are numerically delicate and prone to rounding-mode divergence.

### Study Notes
- This tail chunk emphasizes:
  - very large negative arguments with many `xfail:ibm128-libgcc` (especially non-nearest modes),
  - dense local sweeps around specific negatives (e.g., `-0x3.a8c5...`, `-0x1.a8c117...`) to validate ulp-level rounding transitions.
- Useful audit approach: diff by `(input, format)` across four rounding modes to spot sign flips, 1-ulp jumps, and mode-specific anomalies.
