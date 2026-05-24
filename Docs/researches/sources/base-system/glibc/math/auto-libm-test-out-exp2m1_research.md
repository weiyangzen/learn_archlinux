# Research: sources/base-system/glibc/math/auto-libm-test-out-exp2m1

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-exp2m1`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-exp2m1/chunk-7a1908751b62-00001-of-00002_research.md` |
| 2 | 262144-502997 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-exp2m1/chunk-7a1908751b62-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-7a1908751b62-00001-of-00002`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-exp2m1` (chunk `00001/00002`)

### Purpose
This chunk is a large expected-results dataset for `exp2m1(x)` (`2^x - 1`) in glibc math testing.  
It enumerates inputs and expected outputs across FP formats and rounding modes, including exception/errno expectations.

### Important Symbols / Configuration Seen
- Function under test: `exp2m1`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Status annotations:
  - `inexact-ok`
  - `overflow errno-erange` / `overflow errno-erange-ok`
  - `underflow errno-erange-ok`
  - `xfail:ibm128-libgcc` (expected failure on specific backend)
- Special values/cases:
  - `0`, `-0`, signed zero preservation
  - `plus_infty`
  - `max`, `min`, `min_subnorm`, and negated variants
  - extreme magnitudes (`±100000`, tiny powers like `0x1p-10000`)

### Dependencies (inferred from file content)
- A libm test harness that can:
  - set/check rounding mode,
  - execute per-format variants,
  - validate FP exceptions and errno behavior,
  - handle architecture-specific long double formats and expected-failure tags.
- Tooling that parses this strict line grammar (`= exp2m1 <rounding> <type> <input> : <expected> : <flags...>`).

### Integration Role
Acts as a regression oracle for `exp2m1` correctness/compatibility across architectures and ABIs.  
It validates numerical result, directional rounding behavior, and runtime error signaling, not just approximate value accuracy.

### Risks / Fragility
- Text-baseline brittleness: tiny rounding/ULP changes can flip expected hex outputs.
- Platform divergence risk is explicit (`xfail:ibm128-libgcc`), so backend/compiler/library interactions matter.
- Error-semantic sensitivity (`errno-erange`, overflow/underflow policy) can fail with runtime/libc/toolchain config differences.
- Chunk is partial and ends mid-record, so full-case completeness cannot be assessed from this fragment alone.

### Study Notes
- Negative large inputs approach `-1` with rounding-dependent tie behavior.
- Positive large inputs hit overflow thresholds by format at different points.
- Subnormal/tiny inputs focus on underflow and signed-zero boundary behavior.
- The dataset is intentionally exhaustive around representational edges and near-boundary literals (hex FP perturbations).

### Chunk 2: `chunk-7a1908751b62-00002-of-00002`

## `sources/base-system/glibc/math/auto-libm-test-out-exp2m1` (chunk `00002/00002`)

- **Purpose**
  - This chunk is auto-generated expected-output data for `exp2m1` (`2^x - 1`) correctness tests across floating-point formats and rounding modes.
  - It encodes value expectations plus floating-point exception/`errno` expectations near difficult numerical boundaries.

- **Important schema/tokens in this chunk**
  - Block header pattern: `exp2m1 <input>`.
  - Per-case pattern: `= exp2m1 <rounding> <format> <input-as-seen-by-format> : <expected-result> : <status-tags>`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status tags seen: `inexact-ok`, `overflow`, `underflow`, `errno-erange`, `errno-erange-ok`, `xfail:ibm128-libgcc`, `xfail-rounding:ibm128-libgcc`.

- **What this chunk focuses on**
  - **Overflow edges** around large positive inputs (notably near `0x4p+8` and `0x4p+12`), with finite-max vs `plus_infty` differing by rounding mode/format.
  - **Underflow/subnormal edges** for tiny magnitudes (examples around `0x1p-1021`, `0x1p-16381`, `0x4p-1076`), including signed tiny negatives.
  - **Sign-sensitive tiny inputs** where `-0x0p+0` behavior appears under some rounding directions.
  - **Dense near-ULP probes** around selected midrange values, testing exact rounding transitions.
  - Heavy repetition of similar vectors across formats and neighboring literals, consistent with exhaustive generator sweeps.

- **Dependencies and assumptions**
  - Depends on IEEE-754 behavior, active rounding mode control, exception flags, and `errno` contract.
  - Depends on architecture-specific long-double encodings (`intel96`, `m68k96`, `ibm128`).
  - Depends on libgcc/backend quality for `ibm128` (explicitly marked with expected failures).

- **Integration role**
  - Serves as a golden reference dataset for glibc/libm regression tests of `exp2m1`.
  - Enables cross-format consistency checks and preserves known platform-specific exceptions via `xfail` annotations.

- **Risks / maintenance concerns**
  - `ibm128-libgcc` expected failures are a known accuracy/compliance gap; changes in toolchain behavior can invalidate many lines.
  - Very large generated output is hard to review manually; accidental regeneration drift can be noisy.
  - Duplicate/near-duplicate regions increase diff volume and obscure meaningful behavioral changes.

- **Study notes**
  - Read each `exp2m1 <input>` block as one test point expanded across all rounding/format permutations.
  - Prioritize boundary blocks (overflow/underflow thresholds) and `xfail` lines when triaging regressions.
  - Compare `tonearest` vs directed modes first; most subtle bugs show up as one-ULP directional mismatches.
