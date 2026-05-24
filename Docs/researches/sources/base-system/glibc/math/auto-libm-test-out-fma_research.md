# Research: sources/base-system/glibc/math/auto-libm-test-out-fma

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-fma`
Chunk count: 8

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-fma/chunk-d036e778f0d5-00001-of-00008_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-fma/chunk-d036e778f0d5-00002-of-00008_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-fma/chunk-d036e778f0d5-00003-of-00008_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-fma/chunk-d036e778f0d5-00004-of-00008_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-fma/chunk-d036e778f0d5-00005-of-00008_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-fma/chunk-d036e778f0d5-00006-of-00008_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-fma/chunk-d036e778f0d5-00007-of-00008_research.md` |
| 8 | 1835008-1896880 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-fma/chunk-d036e778f0d5-00008-of-00008_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-d036e778f0d5-00001-of-00008`

## CHUNK Research Notes: `sources/base-system/glibc/math/auto-libm-test-out-fma` (chunk 1/8)

### Purpose
This is an auto-generated expected-results dataset for `fma` (`x*y+z` with single rounding) in glibc/libm tests. It enumerates many input triples and records expected outputs plus FP status/errno expectations across rounding modes and floating formats.

### Important symbols / configuration in this chunk
- **Rounding modes:** `downward`, `tonearest`, `towardzero`, `upward`.
- **FP formats covered:** `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- **Per-case metadata tokens:**
  - `xfail-rounding:ibm128-libgcc` / `xfail:ibm128-libgcc` (known expected failures)
  - `missing-errno` (known errno behavior gap)
  - exception/errno expectations like `inexact`, `underflow`, `errno-erange`, `errno-erange-ok`.
- **Observed focus areas in this chunk:**
  - Signed-zero behavior (`+0` vs `-0`) under different rounding modes.
  - Max/min magnitude boundaries and subnormal/underflow regions.
  - Cross-format consistency checks for `fma` output and flags.

### Dependencies
- Glibc libm test harness/parser for this output format.
- IEEE-754 semantics and `fenv` rounding control.
- Architecture-specific `long double` behavior (`intel96`, `m68k96`) and quad/IBM128 implementations.
- `libgcc` soft-float paths for `ibm128` (explicitly called out by xfail tags).

### Integration role
This file acts as a **golden oracle** for regression/conformance testing of `fma` in glibc math tests. CI/test runs compare runtime results against these lines to validate numerical result, sign-of-zero rules, exception flags, and errno handling per format+rounding mode.

### Risks / caveats
- **XFAIL masking risk:** expected-fail entries (especially `ibm128-libgcc`) can hide real regressions if not periodically reevaluated.
- **Toolchain/arch sensitivity:** outputs depend on FP backend and format implementation details.
- **Errno conformance ambiguity:** repeated `missing-errno` indicates known standards/implementation mismatch zones.
- **Partial view risk:** this is only chunk `1/8` and ends mid-record, so full-case coverage/context is incomplete here.

### Study notes
- Treat each block as:
  1. case header (`fma a b c [annotations]`)
  2. matrix of expected results by rounding mode and type.
- Signed-zero expectations are nontrivial and strongly rounding-mode dependent; these lines are high-value when debugging subtle `fma` regressions.
- Underflow sections are effectively a stress map for denormal handling and errno/flag policy across FP formats.

### Chunk 2: `chunk-d036e778f0d5-00002-of-00008`

## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-fma` (chunk `d036e778f0d5-00002-of-00008`)

### Purpose
This chunk is generated expected-output data for glibc `fma` conformance tests, not implementation code. It enumerates `fma` results across rounding modes, FP formats, and edge-value combinations, plus expected exception/`errno` behavior.

### Important symbols / configuration encoded
- Record shape:  
  `= fma <rounding> <format> <a> <b> <c> : <expected-result> : <status-flags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats/ABIs covered here: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tags seen:
  - Exception expectations: `inexact`, `underflow`, `overflow`.
  - `errno` expectations: `errno-erange`, `errno-erange-ok`.
  - Known failures: `xfail:ibm128-libgcc`.
  - Special diagnostics: `missing-errno` case headers (e.g., `fma -min -min 0 missing-errno`, `fma max max min missing-errno`).

### What this chunk mainly covers
- Large underflow matrix for tiny operands, showing sign-of-zero/subnormal sensitivity by rounding mode.
- Overflow boundary matrix for near-max operands, including finite-max vs `plus_infty` outcomes by rounding mode.
- Cross-format divergence is explicit:
  - `binary64` often overflows where `intel96`/`binary128` remain finite.
  - `ibm128` frequently marked `xfail:ibm128-libgcc` around exception/overflow behavior.

### Dependencies and integration role
- Depends on glibc libm test harness parsing this exact textual schema.
- Depends on target floating-point format implementation and runtime/compiler behavior (notably libgcc paths for `ibm128`).
- Acts as baseline oracle for regression testing in glibc math CI and arch-specific test runs.

### Risks
- High brittleness: tiny FP/rounding changes can produce massive diffs.
- Platform/compiler drift risk, especially around `errno` and exception flags.
- `xfail` entries can hide real regressions if not periodically revalidated.
- Chunk ends mid-record (`= fma upward binary128 0xf.ffff...`), so this is a partial view and should not be treated as complete scenario coverage.

### Study notes
- For underflow cases, compare `upward` vs `downward` to see directed-rounding impact on zero/subnormal sign/magnitude.
- For overflow cases, track when expected result switches between max finite and `plus_infty`; this encodes the rounding-policy contract.
- Use `missing-errno` headers as targeted probes for libc `errno` edge semantics, not numeric-result correctness alone.

### Chunk 3: `chunk-d036e778f0d5-00003-of-00008`

## `sources/base-system/glibc/math/auto-libm-test-out-fma` (chunk `00003/00008`)

### Purpose
Generated expected-output data for glibc `fma` conformance tests. This chunk is dominated by extreme-value cases (near max finite values), checking overflow, infinities, inexact behavior, rounding-mode differences, and errno expectations across FP formats.

### Important symbols / configuration seen
- Record pattern:  
  `= fma <rounding> <format> <x> <y> <z> : <expected> : <flags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Result/status tokens:
  - `plus_infty` / `minus_infty`
  - `inexact`, `overflow`
  - `errno-erange`, `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failure path)
- Scenario marker in chunk: `fma max -max min missing-errno`.

### Dependencies
- glibc libm test harness that parses this auto-generated output format.
- Platform/toolchain FP behavior (especially long double variants and `ibm128` via libgcc).
- IEEE-754 rounding/exception semantics and errno policy (`ERANGE`).

### Integration role
Acts as a golden baseline used by automated math tests to detect regressions in `fma` across architectures/ABIs. It encodes both strict expected results and tolerated platform exceptions (`xfail`, `errno-erange-ok`).

### Risks / fragility
- High architecture sensitivity: `intel96`/`m68k96`/`ibm128` differ materially from `binary64/128`.
- Toolchain coupling: many `ibm128-libgcc` expected failures; changes in libgcc/compiler/runtime may invalidate expectations.
- Large generated-file churn can obscure meaningful diffs.
- Easy to misread `errno-erange` vs `errno-erange-ok` semantics when triaging failures.

### Study notes
- Most lines in this chunk are overflow-boundary permutations with tiny addends (`-0x4p-128`, `-0x8p-972`, etc.) to probe tie/rounding and exception handling.
- `tonearest/upward` frequently produce infinities where `downward/towardzero` keep max finite values.
- For analysis/debugging, group failures first by `(format, rounding, flag-set)`; only then inspect operands. This file is data, not implementation logic.

### Chunk 4: `chunk-d036e778f0d5-00004-of-00008`

## `sources/base-system/glibc/math/auto-libm-test-out-fma` (chunk `d036e778f0d5-00004-of-00008`)

### Purpose
This chunk is generated reference output for `fma` conformance tests, not implementation code. It enumerates expected results/flags for extreme-value inputs across FP formats and rounding modes.

### Important symbols/configuration in this chunk
- Record pattern: `= fma <rounding> <format> <a> <b> <c> : <expected> : <status...>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats covered heavily here: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status markers: `inexact`, `overflow`, `errno-erange`, `errno-erange-ok`, `minus_infty`.
- Expected-failure tags: `xfail:ibm128-libgcc`.
- Scenario labels include `fma max -max -min missing-errno` and `fma -max max min missing-errno`.

### Dependencies
- Depends on IEEE-754 behavior (rounding-direction semantics and exception model).
- Depends on target floating ABI/layout differences (`intel96`, `m68k96`, `ibm128`, `binary128`).
- Depends on libgcc behavior for some `ibm128` cases (explicit xfails).
- Depends on errno policy checks for overflow (`ERANGE` expectations).

### Integration role
Acts as oracle data for glibc/libm automated testing: test runners compare runtime `fma` results and exception/errno behavior against these lines per architecture/format.

### Risks
- Very architecture- and toolchain-sensitive; small backend changes can invalidate many lines.
- `xfail` entries can become stale (bug fixed but expectation left as xfail, or vice versa).
- `missing-errno` scenarios show fragile errno behavior that may regress silently across ports.
- Large generated files are hard to review manually and prone to noisy diffs.

### Study notes
- This chunk is dominated by overflow-boundary stress tests: operands near max finite values (e.g., exponents around `+16380`) combined with tiny addends (`p-128`, `p-1024`, `p-16384`, `p-972`).
- Repeated tuples across rounding modes/formats expose where only low bits, infinity direction, or errno expectations differ.
- `ibm128` behavior diverges frequently from `binary128` in overflow handling, reflected by many `xfail:ibm128-libgcc` lines.

### Chunk 5: `chunk-d036e778f0d5-00005-of-00008`

### `sources/base-system/glibc/math/auto-libm-test-out-fma` (chunk `d036e778f0d5-00005-of-00008`)

**Purpose**
- This chunk is machine-generated expected-output data for `fma` conformance tests in glibc `libm`.
- It focuses on extreme-magnitude operands and checks IEEE-754 behavior for overflow, inexact, rounding-direction differences, and errno handling.

**Important symbols / configuration visible in chunk**
- Test record pattern: `= fma <rounding> <format> <a> <b> <c> : <result> : <flags...>`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Result/status tokens: `plus_infty`, `minus_infty`, `inexact`, `overflow`, `errno-erange`, `errno-erange-ok`, `missing-errno`.
- Expected-failure annotation appears repeatedly for IBM long double path: `xfail:ibm128-libgcc`.
- Named scenario markers present, e.g. `fma -max max -min missing-errno`, `fma -max -max min missing-errno`.

**Dependencies and assumptions**
- Depends on platform-specific long-double implementations and toolchain math runtime behavior (notably `ibm128` + `libgcc` mismatch cases).
- Depends on floating-point environment control (rounding mode + exception status) and libc errno semantics.
- Uses hexadecimal floating literals at boundary exponents (e.g., near `+16380`, `+2044`, very small addends like `0x2p-16384`, `0x8p-972`).

**Integration role**
- Serves as a golden-output oracle consumed by glibc math test harnesses.
- Encodes per-format/per-rounding expected outcomes so regressions in `fma` implementation, exception signaling, or errno propagation are caught.

**Risks / maintenance concerns**
- Highly sensitive to ABI/compiler/runtime differences; expected outputs may drift across architectures or libgcc variants.
- `missing-errno` scenario labels indicate fragile errno expectations in overflow-edge cases.
- Dense generated text is hard to review manually; accidental edits are difficult to detect semantically.

**Study notes**
- This chunk is dominated by sign-combination overflow matrices (`-max * +max + tiny`, `-max * -max + tiny`, etc.).
- Clear pattern: directed rounding changes finite-saturation vs infinity expectations near overflow boundaries.
- IBM128 lines explicitly document known divergences, useful when triaging platform-specific CI failures.

### Chunk 6: `chunk-d036e778f0d5-00006-of-00008`

### `sources/base-system/glibc/math/auto-libm-test-out-fma` (chunk `d036e778f0d5-00006-of-00008`)

- **Purpose**
  - This chunk is expected-output data for glibc `fma` math tests, not algorithm code.
  - It enumerates many `fma(a,b,c)` cases and the exact expected result/flags per rounding mode and FP format.

- **Important symbols/configuration visible in chunk**
  - Record shape: `= fma <rounding> <format> <a> <b> <c> : <expected> : <status-flags>`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - Formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status annotations: `inexact`, `overflow`, `underflow`, `errno-erange`, `errno-erange-ok`, `underflow:before-rounding`, `missing-errno`.
  - Known expected failures: `xfail:ibm128-libgcc` appears repeatedly for `ibm128` overflow/errno behavior.

- **Dependencies inferred from content**
  - Depends on libm test harness/parser that consumes this exact textual grammar.
  - Depends on architecture/type-specific long-double backends (`intel96`, `m68k96`, `ibm128`) and `libgcc` behavior for some `ibm128` paths.
  - Depends on floating-point environment semantics (rounding modes + exception/errno policy).

- **Integration role**
  - Acts as a golden baseline in glibc math regression tests: runtime `fma` results are compared against these lines.
  - Encodes cross-format conformance expectations, including platform-specific allowances (`xfail`, `errno-erange-ok`).

- **Risks in this area**
  - Very high brittleness: tiny textual/value changes can break many tests.
  - Platform drift risk: `ibm128` expectations and `xfail` tags may become stale if compiler/runtime behavior changes.
  - Exception-policy ambiguity risk (`errno-erange` vs `errno-erange-ok`, `underflow:before-rounding`) can cause false regressions if harness logic changes.
  - This chunk is truncated mid-record, so local interpretation must account for incomplete context.

- **Study notes**
  - This segment is dominated by boundary/overflow and underflow-near-subnormal cases, especially with large-magnitude negatives and tiny addends.
  - It includes curated named blocks (for example `fma -max -max -min missing-errno`) plus targeted decimal/hex cases probing cancellation and tie/rounding behavior.
  - For future analysis, track differences by `(rounding mode, format)` first; most variation is in final ulp, overflow-to-infinity decisions, and errno/exception tags.

### Chunk 7: `chunk-d036e778f0d5-00007-of-00008`

## Chunk: `chunk-d036e778f0d5-00007-of-00008`
**Source file:** `sources/base-system/glibc/math/auto-libm-test-out-fma` (partial view)

### Purpose
This chunk is autogenerated expected-output data for `fma` tests in glibc/libm. It enumerates expected results per rounding mode and floating-point format, including exception/errno expectations.

### Important symbols and configuration visible in this chunk
- Test case header pattern: `fma <x> <y> <z> [optional tags]`.
- Per-result line pattern: `= fma <rounding> <format> <x> <y> <z> : <expected> : <flags>`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats/types: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Exception/annotation tags seen: `inexact`, `underflow`, `underflow:before-rounding`, `errno-erange-ok`, `errno-erange`, `missing-errno`, `xfail:ibm128-libgcc`.

### Dependencies
- Depends on libm `fma` behavior and IEEE-754 rounding semantics.
- Depends on target floating-point ABI differences (notably `intel96`, `m68k96`, `ibm128`, `binary128`).
- Depends on test harness support for exception/errno checking and expected-failure markers (`xfail`), including `ibm128` toolchain/libgcc behavior.

### Integration role
- Acts as a golden-output oracle for glibc math regression tests.
- Verifies consistency of fused multiply-add across architectures, precisions, and rounding modes.
- Encodes expected platform-specific divergences explicitly (e.g., `xfail:ibm128-libgcc`) to keep CI signal meaningful.

### Risks and fragility
- Very high sensitivity to formatting/value exactness; any regeneration drift can cause large diffs.
- Cross-format differences are intentional in many places; naive normalization can introduce false failures.
- `missing-errno`/`errno-*` annotations indicate errno behavior is a compatibility hot spot; changes can silently alter pass/fail interpretation.
- `xfail` entries can mask real regressions if not periodically reviewed.

### Study notes
- This chunk is heavily focused on edge behavior:
  - Subnormal boundaries and underflow near min normals (especially `p-1022`, `p-1074`, `p-16382`, `p-16445` ranges).
  - Cancellation cases (`a*b` nearly canceled by `c`).
  - Large-magnitude plus tiny correction cases to validate one-ulp direction under each rounding mode.
  - Extreme exponent stress vectors for extended/quad formats.
- Practical parsing heuristic:
  - First read the case header.
  - Compare expected values across rounding modes for each format.
  - Then inspect exception/errno tags to understand behavioral contract beyond numeric result.

### Chunk 8: `chunk-d036e778f0d5-00008-of-00008`

## `sources/base-system/glibc/math/auto-libm-test-out-fma` (chunk 8/8)

### Purpose
This chunk is the tail of a generated expected-output corpus for `fma` libm tests. It encodes oracle results for many hard IEEE-754 edge cases, mainly around rounding, subnormals, overflow/underflow, and errno/exception behavior.

### Important symbols / format cues
- Test case header lines: `fma <a> <b> <c> [missing-errno]`.
- Expected-result lines start with `= fma <rounding-mode> <format> ... : <result> : <flags>`.
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered in this chunk: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status tokens seen: `inexact`, `underflow`, `underflow:before-rounding`, `overflow`, `errno-erange`, `errno-erange-ok`, `missing-errno`, `plus_infty`, `minus_infty`.

### Dependencies
- Depends on glibc’s libm test harness/parser that understands this line grammar and compares per-format/per-rounding expectations.
- Depends on platform/libc floating-point environment behavior (`fenv` flags, errno policy) and format availability (e.g., extended precision variants).

### Integration role
- Acts as a golden-results artifact for regression testing `fma`.
- Validates cross-format consistency and intentional differences (e.g., one rounding mode overflows while others stay finite; before-vs-after-rounding underflow classification).
- Provides architecture-sensitive expectations (notably `intel96`/`m68k96` vs IEEE binary formats).

### Risks / fragility
- Extremely strict textual expectations make tests sensitive to tiny backend/runtime changes.
- `missing-errno` and `errno-erange-ok` indicate nuanced policy handling; mismatches can be toolchain- or platform-specific.
- Underflow classification (`underflow` vs `underflow:before-rounding`) is a known portability pain point.
- Mixed-format expected outputs increase maintenance burden and can hide whether failures are algorithmic vs environment/configuration issues.

### Study notes
- This chunk heavily stresses:
  - Minimum-subnormal regions (e.g., `p-16494`) and cancellation near subnormal boundaries.
  - Near-maximum finite magnitudes with sign combinations that flip overflow behavior by rounding mode.
  - Cross-format ULP-difference fingerprints (same operation, different final hex across formats/modes).
- For debugging failures, first bucket by:
  1. format,
  2. rounding mode,
  3. flag/errno mismatch vs numeric mismatch,
  then isolate whether the issue is computation, rounding, or exception-reporting policy.
