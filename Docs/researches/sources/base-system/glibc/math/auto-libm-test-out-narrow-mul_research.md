# Research: sources/base-system/glibc/math/auto-libm-test-out-narrow-mul

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-narrow-mul`
Chunk count: 9

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-mul/chunk-70c2735652dc-00001-of-00009_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-mul/chunk-70c2735652dc-00002-of-00009_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-mul/chunk-70c2735652dc-00003-of-00009_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-mul/chunk-70c2735652dc-00004-of-00009_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-mul/chunk-70c2735652dc-00005-of-00009_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-mul/chunk-70c2735652dc-00006-of-00009_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-mul/chunk-70c2735652dc-00007-of-00009_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-mul/chunk-70c2735652dc-00008-of-00009_research.md` |
| 9 | 2097152-2103519 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-mul/chunk-70c2735652dc-00009-of-00009_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-70c2735652dc-00001-of-00009`

### `sources/base-system/glibc/math/auto-libm-test-out-narrow-mul` (CHUNK `70c2735652dc-00001-of-00009`)

- **Purpose**
  - Generated conformance/output data for `mul` in glibc/libm “narrow” tests.
  - Encodes expected results for many operand pairs under multiple floating formats and rounding modes.

- **Important symbols/configuration seen**
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Case headers like `mul 0 -0`, `mul max max`, `mul max -max`.
  - Per-line schema appears as:  
    `= mul <rounding> <format>:arg_fmt(...) <lhs> <rhs> : <expected> : <flags>`
  - Flags/annotations include `inexact`, `overflow`, `errno-erange`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.

- **Dependencies**
  - Depends on libm test harness/parser that consumes this textual baseline format.
  - Depends on platform floating-point ABI behavior (notably 80/96-bit extended formats and `ibm128` behavior).
  - `xfail:ibm128-libgcc` indicates known dependency-specific mismatches against libgcc implementation.

- **Integration role**
  - Acts as oracle data for regression testing of multiplication edge behavior across architectures and rounding modes.
  - Verifies sign-of-zero behavior, overflow directionality, finite-saturation vs infinity under rounding, and errno/exception signaling expectations.

- **Risks / maintenance concerns**
  - High brittleness: tiny FP or toolchain changes can cause broad diff churn.
  - `xfail` lines can mask real regressions if not periodically revalidated.
  - Cross-format expectations are easy to misread without strict parser/grammar understanding.
  - This chunk is partial (1/9), so global coverage and file-level metadata are not fully visible yet.

- **Study notes**
  - Early lines confirm IEEE sign rules for zero multiplication (`0 * -0 -> -0`, `-0 * -0 -> +0`).
  - Overflow expectations vary by rounding mode as expected (`towardzero/downward` often produce max finite where `tonearest/upward` may produce infinities, sign-dependent).
  - Extended formats (`intel96`, `m68k96`, `binary128`) often retain finite huge results where narrower formats overflow.
  - `ibm128` shows repeated expected-failure annotations, making it a key portability hotspot to investigate in later chunks.

### Chunk 2: `chunk-70c2735652dc-00002-of-00009`

## `sources/base-system/glibc/math/auto-libm-test-out-narrow-mul` (chunk 2/9)

- **Purpose**: This chunk is generated expected-output data for glibc `libm` multiplication (`mul`) narrow/edge tests, not implementation code. It records per-platform/per-format behavior for extreme operands.
- **What this chunk covers**: Mostly overflow and underflow boundaries, including sections like `mul -max -max`, `mul min min`, and `mul min -min`, with many cross-format comparisons.
- **Key symbols/fields in each line**:
  - `mul <rounding-mode> <format>:arg_fmt(...) <a> <b> : <result> : <flags>`
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
  - Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
  - Result markers: finite hex float, `plus_infty`, `minus_infty`, signed zero
  - Exception/errno markers: `inexact`, `overflow`, `underflow`, `errno-erange`, `errno-erange-ok`
  - Expected-failure annotations: `xfail:ibm128-libgcc`
- **Important configuration signal**: `arg_fmt(...)` parameters vary per case and encode test format/exponent/precision setup used by the generator; this chunk relies on that metadata for reproducibility.
- **Dependencies**: Depends on glibc’s auto-libm test generator/harness, IEEE-754 rounding/exception semantics, architecture-specific FP formats, and toolchain behavior (notably `libgcc` for IBM long double paths).
- **Integration role**: Acts as a baseline oracle consumed by test comparison logic in glibc math testing; pass/fail is determined by matching runtime output against lines like these.
- **Notable behavior patterns**:
  - Overflow cases differ by rounding mode (`tonearest/upward` often `±infty`; `towardzero/downward` can clamp to largest finite with `errno-erange-ok`).
  - Underflow cases show sign-sensitive zero/subnormal outcomes; upward/downward can force minimal signed subnormal instead of signed zero.
  - `ibm128` repeatedly carries `xfail` tags, indicating known divergence vs expected ideal behavior.
- **Risks**:
  - High brittleness to platform/toolchain changes (especially `ibm128-libgcc`).
  - Large generated text is hard to review manually; easy to misread regressions without tooling.
  - Semantics encoded in status tokens (`errno-erange-ok` vs `errno-erange`) are subtle and can cause false alarms if parser logic drifts.
- **Study notes**:
  - Treat this file as generated artifact; investigate generator inputs/rules for root-cause analysis.
  - For debugging failures, first group by `(format, rounding mode, exception flags)` and then compare sign/infinity/finite-boundary mismatches.
  - Prioritize non-`xfail` diffs; `xfail` lines document known tolerated discrepancies.

### Chunk 3: `chunk-70c2735652dc-00003-of-00009`

### CHUNK `chunk-70c2735652dc-00003-of-00009` (`auto-libm-test-out-narrow-mul`)

**Purpose**
- Generated expected-output data for glibc/libm multiplication (`mul`) narrow/edge behavior.
- This chunk is dominated by underflow/subnormal boundary cases across float formats and rounding modes, including sign combinations (`-min * min`, `min_subnorm * min_subnorm`, etc.).

**Important symbols / format cues**
- Record shape:  
  `= mul <rounding> <format>:arg_fmt(...) <op1> <op2> : <result> : <flags>`
- Rounding modes seen: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status annotations:
  - `inexact underflow errno-erange` (strict underflow+errno expectation)
  - `errno-erange-ok` (relaxed/accepted variant)
  - `xfail:ibm128-libgcc` (known expected failures for ibm128 via libgcc path)

**Dependencies**
- glibc math test harness/output generator.
- IEEE-754 behavior (rounding direction, subnormals, signed zero, exceptions).
- `fenv`/`errno` handling in libc/toolchain.
- Architecture-specific long-double implementations (`intel96`, `m68k96`, `ibm128`) and libgcc behavior.

**Integration role**
- Acts as a regression oracle in source-tree testing: actual libm `mul` results/flags are compared against this baseline.
- Encodes cross-ABI expectations so CI can catch rounding/underflow/errno regressions and architecture-specific deviations.

**Risks**
- High brittleness to platform/toolchain changes (especially `ibm128-libgcc`, long-double ABI differences).
- Easy to misread: many near-duplicate lines differ only by sign, rounding direction, or one-bit subnormal magnitude.
- `errno` expectations (`errno-erange` vs `errno-erange-ok`) can drift with standards interpretation or implementation updates.
- Partial chunk ends mid-record; full-case interpretation needs neighboring chunks.

**Study notes**
- Directed rounding behavior is explicit: for negative tiny products, `downward` often yields the negative minimal subnormal, while `upward`/`towardzero`/`tonearest` often produce signed zero (and vice versa for positive tiny products).
- `arg_fmt(exp,...)` tuples systematically sweep exponent-edge operands (normal min, subnormal min, cross-format minima), useful for mapping exact underflow boundaries per format.
- Track `xfail` density by format to separate true regressions from known toolchain limitations.

### Chunk 4: `chunk-70c2735652dc-00004-of-00009`

## Chunk: `sources/base-system/glibc/math/auto-libm-test-out-narrow-mul` (bytes 786432–1048576)

- **Purpose:** Generated expected-output corpus for glibc/libm narrow multiplication tests (`mul`), focused here on edge-case rounding and exception behavior.
- **Observed scope in this chunk:** Heavy concentration on underflow/subnormal scenarios (`min_subnorm`, `-min_subnorm`, very small exponents like `-1074`, `-16494`), plus sanity/exactness cases (`1*2`, sign combinations) and precision-stress cases near `1.0`.
- **Important symbols/fields:**  
  `= mul <rounding> <format>:arg_fmt(...) <lhs> <rhs> : <result> : <status>`  
  where `<rounding>` includes `downward|tonearest|towardzero|upward`; `<format>` includes `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`; status tokens include `inexact`, `underflow`, `errno-erange`, and `-ok`.
- **Configuration behavior encoded:** Rounding-mode-dependent expectations are explicit; many rows show direction-sensitive result changes (e.g., `upward` yielding minimal nonzero vs other modes yielding signed zero).
- **Cross-format behavior captured:** Same input vectors are replayed across FP formats/ABIs to validate ABI-specific long double and quad behavior consistency.
- **Expected known failures:** `xfail:ibm128-libgcc` appears frequently, marking accepted divergences for IBM 128-bit path/toolchain behavior.
- **Dependencies implied:** glibc math test harness, floating-point environment controls (rounding mode + exception flags), errno handling, platform-specific FP backends (notably libgcc for `ibm128`).
- **Integration role:** Acts as a golden-output artifact for automated test comparison; regressions are detected by diffing runtime test output against this file.
- **Risks:**  
  Architecture/toolchain drift can invalidate baselines.  
  `xfail` entries can hide real regressions if stale.  
  Very large autogenerated files are hard to review manually and prone to merge/churn noise.
- **Study notes:**  
  This chunk is mid-stream and truncated at the end, so no section boundaries/footer visible here.  
  Most value comes from pattern-level reading (rounding/format/flag matrix), not line-by-line inspection.  
  For root-cause analysis, map failing lines back to `arg_fmt(...)` inputs and rounding mode first, then check format-specific expectations and `xfail` qualifiers.

### Chunk 5: `chunk-70c2735652dc-00005-of-00009`

### CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-narrow-mul` (chunk `00005/00009`)

**Purpose**
- This is generated expected-output data for glibc `libm` multiplication (`mul`) narrow/rounding conformance tests, not handwritten logic.
- The chunk is a dense result matrix for many operand pairs near rounding boundaries (mostly around `1.0` results).

**Important symbols / configuration observed**
- Record format is consistent:
  - `= mul <rounding-mode> <fp-format>:arg_fmt(...) <arg1> <arg2> : <expected> : [flags]`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- `arg_fmt(...)` parameters vary by case and appear to encode test-shaping metadata (precision/exponent window).
- IEEE exception flag shown frequently: `inexact`.
- Case separators like `mul 0x... 0x...` introduce new operand families.

**Dependencies / integration role**
- Depends on glibc auto-test generation and the floating-point environment model (rounding mode + exception flags).
- Encodes architecture/ABI-specific expectations (notably `intel96`, `m68k96`, `ibm128`), so it is an oracle for cross-platform math behavior.
- Consumed by libm test harness comparisons; mismatches indicate regression in arithmetic, rounding, or exception handling.

**Risks**
- High churn/noise: tiny numeric changes can create very large diffs.
- Easy to misread as source code; this is data and should generally be regenerated, not manually edited.
- Platform-specific long-double formats can produce legitimate divergences if toolchain/target assumptions change.
- This chunk is partial (starts/ends mid-stream), so isolated interpretation can miss surrounding case context.

**Study notes**
- Many cases intentionally straddle boundaries where one mode returns `< 1`, another returns `1`, and `upward` may step to the next representable value.
- Useful triage pattern: first compare by tuple `(rounding mode, fp format, arg_fmt, args)` and then inspect `inexact` presence/absence.
- `binary128`/`ibm128` lines often reveal subtle ulp differences even when lower-precision formats collapse to the same printed value.

### Chunk 6: `chunk-70c2735652dc-00006-of-00009`

### CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-narrow-mul` (chunk `00006/00009`)

- **Purpose**: This chunk is generated reference output for glibc/libm multiplication (`mul`) conformance tests, focused on narrow/edge rounding behavior across floating-point formats and rounding modes.
- **Observed structure/symbols**:
  - Case headers like `mul <arg1> <arg2>` define one input pair.
  - Per-mode result rows: `= mul {downward|tonearest|towardzero|upward} <format>:arg_fmt(...) ... : <expected> : <flags>`.
  - Formats covered repeatedly: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status/exception tags include `inexact`, `underflow`, `underflow:before-rounding`, `errno-erange-ok`, `missing-underflow:arg-ibm128`, and `underflow-ok:arg-ibm128`.
- **Important configuration semantics in this chunk**:
  - `arg_fmt(...)` appears to encode test-input precision/exponent shaping for boundary generation.
  - Rounding-mode differentiation is explicit and frequently changes only the last bit(s), showing ULP-boundary validation.
  - `ibm128` has special handling markers (`missing-underflow...`), indicating known ABI/format-specific expectations.
- **Dependencies/integration role**:
  - Depends on the glibc math test harness/parser that understands this exact text grammar.
  - Integrates as a golden-output artifact used to compare runtime math results and FP exception/errno behavior across architectures and long-double variants.
- **Key risk areas evidenced here**:
  - **Portability sensitivity**: long-double formats (`intel96`/`m68k96`/`ibm128`) and underflow signaling differ; brittle across toolchains/targets.
  - **Flag correctness risk**: many cases rely on subtle distinctions (`underflow` vs `underflow:before-rounding`), easy source of regressions.
  - **Parser fragility**: strict colon-delimited format; even tiny formatting drift can break comparisons.
  - **Boundary-heavy cases**: subnormal/near-min exponent tests dominate; likely to expose platform-specific FENV/errno behavior.
- **Study notes**:
  - This chunk emphasizes:
    - near-1.0 tie cases,
    - large product cases,
    - denormal/subnormal transitions,
    - signed-zero propagation (`0 * negative -> -0`).
  - Some lines have empty trailing flag fields (`... :`) meaning “no extra exception annotation” in this format.
  - Chunk ends mid-record (`... -0x0p+`), so final case interpretation requires adjacent chunks.

### Chunk 7: `chunk-70c2735652dc-00007-of-00009`

### Chunk Notes: `sources/base-system/glibc/math/auto-libm-test-out-narrow-mul` (chunk `70c2735652dc-00007-of-00009`)

**Purpose**
- This chunk is auto-generated **test output data** for `mul` in glibc/libm “narrow” tests, not implementation code.
- It records expected/observed behavior for multiplication across rounding modes, FP formats, and edge-case inputs (especially subnormal/underflow boundaries).

**Important symbols / configuration visible in this chunk**
- Record shape:  
  `= mul <rounding> <format>:arg_fmt(...) <a> <b> : <result> : <flags>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats exercised: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Frequent status annotations:
  - `inexact`, `underflow`, `underflow:before-rounding`
  - `errno-erange`, `errno-erange-ok`
  - `underflow-ok:arg-ibm128`
  - `xfail:ibm128-libgcc`
  - `missing-underflow:arg-ibm128`
- Boundary-heavy exponents/precisions in `arg_fmt`, e.g. around `-149`, `-1074`, `-16382`, `-16445..-16447`, and precisions like `24/53/57/64/69`.

**Dependencies**
- Depends on the libm test generator/harness and target FP environment:
  - per-target floating formats and long-double variants
  - runtime rounding-mode control
  - exception/errno behavior (`FE_UNDERFLOW`, `FE_INEXACT`, `ERANGE`)
  - platform/compiler runtime differences (explicitly visible for `ibm128-libgcc`).

**Integration role**
- Acts as regression oracle/baseline input for automated math test comparison in glibc.
- Captures cross-format consistency and intentional per-format divergence (e.g., different underflow rounding outcomes near tininess thresholds).

**Risks / watchpoints**
- `xfail:ibm128-libgcc` can hide genuine regressions if over-broad.
- `missing-underflow:arg-ibm128` markers indicate known mismatches/gaps that need triage.
- Underflow semantics (`before-rounding` vs post-rounding) are subtle and platform-sensitive; easy source of false positives/negatives.
- Signed-zero behavior is heavily exercised here; sign propagation bugs can be missed if diff tooling normalizes `+0/-0`.

**Study notes**
- This chunk is dominated by **tiny operand** and **just-above-1 multiplier** cases to force rounding-edge transitions.
- It includes many sign combinations (`-0`, `+0`, positive/negative tiny numbers) and demonstrates expected directional differences among rounding modes.
- For analysis tooling, key by tuple: `(operation, rounding, format, arg_fmt, a, b)` and diff result/flags separately.

### Chunk 8: `chunk-70c2735652dc-00008-of-00009`

### CHUNK `chunk-70c2735652dc-00008-of-00009`  
Source: `sources/base-system/glibc/math/auto-libm-test-out-narrow-mul` (partial view)

**Purpose**
- This chunk is auto-generated expected-output data for glibc/libm multiplication (`mul`) narrow tests.
- It enumerates per-case expected results across rounding modes and floating formats, including exception/errno expectations.

**Important symbols / configuration in the data**
- Record shape is mostly:
  - `= mul <rounding> <format>:arg_fmt(...) <x> <y> : <expected> : <status flags>`
- Rounding modes seen: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats/ABIs covered: `binary32`, `binary64`, `binary128`, `intel96`, `m68k96`, `ibm128`.
- Frequent flags/tags:
  - `inexact`, `underflow`, `underflow:before-rounding`
  - `errno-erange` / `errno-erange-ok`
  - `underflow-ok:arg-ibm128`
  - `xfail:ibm128-libgcc`
  - `missing-underflow:arg-ibm128` (notable anomaly markers)

**Dependencies implied**
- Consumed by glibc math test harness and generated by libm test generators.
- Depends on target FP format semantics (especially long double variants and IBM128 behavior).
- Depends on runtime/compiler support differences (`ibm128-libgcc` xfail tagging).

**Integration role**
- Acts as a golden-reference table for conformance/regression tests in extreme-value multiplication.
- Validates not only numeric results but also exception signaling and errno policy by mode/format.

**Key risks / observations**
- Heavy concentration around boundary exponents (`-1074`, `-16382`, `-16445..-16447`) and signed-zero behavior indicates underflow-edge sensitivity.
- `underflow` vs `underflow:before-rounding` distinctions are critical and platform-dependent; easy source of false regressions.
- Repeated `xfail:ibm128-libgcc` and `missing-underflow:arg-ibm128` entries indicate known unresolved compatibility gaps.
- As generated text, this file is high-noise and diff-brittle; manual edits are risky.

**Study notes**
- Treat this as expected-results data, not algorithmic implementation.
- For debugging failures, parse by tuple: `(op, rounding, format, arg_fmt, operands)` and compare flags separately from numeric result.
- Follow-up in adjacent chunk(s) should confirm whether `missing-underflow:arg-ibm128` entries are isolated or systematic near the same operand classes.

### Chunk 9: `chunk-70c2735652dc-00009-of-00009`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-narrow-mul` (chunk `...00009-of-00009`)

### Purpose
This chunk is generated expected-output data for `mul` narrow libm tests, focused on extreme tiny-magnitude products near underflow/subnormal boundaries. It records per-rounding-mode/per-float-format expected result literals plus floating-point exception expectations.

### Important symbols/configuration
- `mul downward|tonearest|towardzero|upward`: IEEE-754 rounding-mode variants under test.
- `arg_fmt(0,1,-16447,65|69)`: encoded test-input descriptor (format metadata used by generator/harness).
- Float format tags: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status annotations:
  - `inexact`, `underflow`
  - `underflow:before-rounding` (tininess-detection sensitivity)
  - `underflow-ok:*`, `errno-erange`, `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failure path)

### Dependencies
- glibc libm auto-test harness/parser for this line-oriented format.
- Platform/compiler floating-point backends for each format (`intel96`, `m68k96`, `ibm128`, etc.).
- `libgcc` behavior is explicitly depended on for `ibm128` xfail-marked cases.
- Runtime FP environment semantics (rounding mode, exception flags, errno behavior).

### Integration role
This file acts as a golden baseline consumed by automated math tests. CI/regression runs compare actual computed/flagged outcomes against these entries to detect libm behavior changes across architectures and formats.

### Risks
- Text baselines are fragile: tiny backend changes can trigger large diffs.
- `xfail:ibm128-libgcc` can hide real regressions if stale.
- Mixed tininess/underflow conventions (`before-rounding` vs regular) can cause false failures across targets.
- Cross-format expectations are intentionally divergent; incorrect normalization of results in tooling could mis-report failures.

### Study notes
- Inputs shown are two negative values, so expected products are positive tiny values or zero (with underflow/inexact).
- Upward rounding often yields smallest nonzero subnormal (`0x8p-152`, `0x4p-1076`) where other modes produce `0x0p+0`.
- Extended formats (`intel96`, `m68k96`, `binary128`) preserve more near-boundary nonzero detail than `binary32/64`.
- This tail chunk appears to cover repeated boundary scenarios with minor mantissa perturbations to validate rounding-direction edge behavior.
