# Research: sources/base-system/glibc/math/auto-libm-test-out-narrow-sqrt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-narrow-sqrt`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-sqrt/chunk-4acc052eb2a9-00001-of-00002_research.md` |
| 2 | 262144-412891 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-sqrt/chunk-4acc052eb2a9-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-4acc052eb2a9-00001-of-00002`

## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-narrow-sqrt` (chunk `4acc052eb2a9-00001`)
- **Purpose:** Generated oracle/output log for glibc `libm` `sqrt` narrow tests, recording expected results across FP formats and rounding modes, including exception/`errno` expectations.
- **Observed structure:** Repeating blocks start with `sqrt <input>`, then lines like `= sqrt <rounding> <format>:arg_fmt(...) <input-hex> : <result-hex> : <flags>`.
- **Important symbols/configuration:**
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status markers: `inexact`, `underflow`, `overflow`, `errno-erange`, `errno-erange-ok`.
  - Special values: signed zero (`-0x0p+0` preserved), `plus_infty`.
  - `arg_fmt(...)` appears to encode test-case metadata/normalization parameters (exact field meaning not derivable from this chunk alone).
- **Dependencies (inferred from output type):**
  - glibc math test harness that drives `sqrt` across formats.
  - IEEE-754 floating-point environment (`fenv`) and per-rounding-mode execution.
  - Architecture-specific long-double backends (`intel96`, `m68k96`, `ibm128`, `binary128`).
- **Integration role:** Acts as a regression baseline/reference output for automated conformance checks in glibc math; likely diffed/validated during test runs to catch numeric or exception-behavior regressions.
- **Key behaviors captured in this chunk:**
  - Exact cases (`0`, `-0`, `4`, `0.25`, `2209`) match expected exact roots.
  - Inexact rounding differences are explicit (e.g., `sqrt 2` changes last bit under `upward` vs other modes).
  - Boundary stress around huge values (near max normal) and tiny/subnormal values (near `0x1.000...p-1022`) with overflow/underflow and `errno` expectations.
  - Cross-format result divergence is intentional and documented at ULP granularity.
- **Risks / review concerns:**
  - Very large generated file: hard to review manually; easy to miss real regressions in noisy diffs.
  - Platform/toolchain variability risk, especially around `errno-erange-ok` and extended formats.
  - Parsers consuming this output must treat flags and signed-zero carefully; naive parsing could lose semantic checks.
  - Chunk is partial and truncates mid-line (`= sqr`), so full-case continuity is not guaranteed here.
- **Study notes:**
  - Best read as a machine oracle, not hand-edited source.
  - For analysis, sample by category: exact roots, irrational roots, max finite inputs, subnormal corridors, and per-rounding deltas.
  - If building tooling, key fields to extract are: input token, format, rounding mode, result hex, and trailing status flags.

### Chunk 2: `chunk-4acc052eb2a9-00002-of-00002`

## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-narrow-sqrt` (chunk-4acc052eb2a9-00002-of-00002)

- **Purpose**
  - This chunk is generated conformance output for `sqrt` in glibc’s auto-libm tests, focused on **narrowing/cross-format behavior** and **rounding-mode-sensitive expected results**.
  - It records expected result values and status flags, not implementation code.

- **Important symbols / configuration seen**
  - Operation variants: `sqrt downward`, `tonearest`, `towardzero`, `upward`.
  - Floating formats under comparison: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Case descriptors like `arg_fmt(a,b,c,d)` encode per-case exponent/precision-style metadata for input/result domains.
  - Status/exception markers: `inexact`, `underflow`, `overflow`, `errno-erange`, `errno-erange-ok`, `plus_infty`.
  - Known expected-failure annotations: `xfail:ibm128-libgcc`.

- **Dependencies inferred from content**
  - Depends on glibc libm test generation/execution pipeline (auto-generated expected-output format).
  - Depends on IEEE-754 rounding mode handling and floating-point exception/`errno` semantics.
  - Depends on target-specific long-double backends and toolchain behavior (`intel96`, `m68k96`, `ibm128`, and `libgcc` paths).

- **Integration role**
  - Acts as a golden-output artifact for regression testing `sqrt` across ABIs/FP formats.
  - Encodes architecture/toolchain quirks explicitly (`xfail` lines) so CI can distinguish known deviations from regressions.

- **Key risks / maintenance concerns**
  - Text-output brittleness: tiny backend rounding changes can cause large diff churn.
  - Platform drift risk: `ibm128-libgcc` xfails may hide real regressions if assumptions become stale.
  - Semantics coupling risk: changes to errno/exception policy (or test harness policy for `*-ok`) can invalidate many lines at once.
  - Partial-chunk limitation: this view has no file header/comments, so generation provenance must be confirmed from earlier chunk or harness files.

- **Study notes**
  - This chunk heavily exercises boundary regions:
    - Near `1` from above/below (`0x1.000...`, `0x1.ffff...`).
    - Near max inputs (`sqrt max`) with overflow behavior in narrower targets.
    - Near minimum normal/subnormal (`sqrt min`, `sqrt min_subnorm`) with underflow and directed-rounding asymmetry.
  - Repeated patterns show expected monotonicity under directed rounding (downward/towardzero ≤ tonearest ≤ upward) with format-specific tie outcomes.
