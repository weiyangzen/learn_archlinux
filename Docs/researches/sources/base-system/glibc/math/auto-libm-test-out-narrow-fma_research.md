# Research: sources/base-system/glibc/math/auto-libm-test-out-narrow-fma

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-narrow-fma`
Chunk count: 23

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-fma/chunk-f5226a69f103-00001-of-00023_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-fma/chunk-f5226a69f103-00002-of-00023_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-fma/chunk-f5226a69f103-00003-of-00023_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-fma/chunk-f5226a69f103-00004-of-00023_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-fma/chunk-f5226a69f103-00005-of-00023_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-fma/chunk-f5226a69f103-00006-of-00023_research.md` |
| 7 | 1572864-1835008 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-fma/chunk-f5226a69f103-00007-of-00023_research.md` |
| 8 | 1835008-2097152 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-fma/chunk-f5226a69f103-00008-of-00023_research.md` |
| 9 | 2097152-2359296 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-fma/chunk-f5226a69f103-00009-of-00023_research.md` |
| 10 | 2359296-2621440 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-fma/chunk-f5226a69f103-00010-of-00023_research.md` |
| 11 | 2621440-2883584 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-fma/chunk-f5226a69f103-00011-of-00023_research.md` |
| 12 | 2883584-3145728 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-fma/chunk-f5226a69f103-00012-of-00023_research.md` |
| 13 | 3145728-3407872 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-fma/chunk-f5226a69f103-00013-of-00023_research.md` |
| 14 | 3407872-3670016 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-fma/chunk-f5226a69f103-00014-of-00023_research.md` |
| 15 | 3670016-3932160 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-fma/chunk-f5226a69f103-00015-of-00023_research.md` |
| 16 | 3932160-4194304 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-fma/chunk-f5226a69f103-00016-of-00023_research.md` |
| 17 | 4194304-4456448 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-fma/chunk-f5226a69f103-00017-of-00023_research.md` |
| 18 | 4456448-4718592 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-fma/chunk-f5226a69f103-00018-of-00023_research.md` |
| 19 | 4718592-4980736 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-fma/chunk-f5226a69f103-00019-of-00023_research.md` |
| 20 | 4980736-5242880 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-fma/chunk-f5226a69f103-00020-of-00023_research.md` |
| 21 | 5242880-5505024 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-fma/chunk-f5226a69f103-00021-of-00023_research.md` |
| 22 | 5505024-5767168 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-fma/chunk-f5226a69f103-00022-of-00023_research.md` |
| 23 | 5767168-5822482 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-narrow-fma/chunk-f5226a69f103-00023-of-00023_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-f5226a69f103-00001-of-00023`

## CHUNK Research Notes: `sources/base-system/glibc/math/auto-libm-test-out-narrow-fma` (partial)

### Purpose
This chunk is a generated **expected-results dataset** for `fma` (fused multiply-add) tests in glibc’s libm test system, focused on many corner cases (signed zero, overflow, underflow, infinities, max/min ranges).

### Important symbols / configuration
- Test case header pattern: `fma <a> <b> <c>`.
- Per-case expectation lines enumerate:
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Encoded input/expected form: `arg_fmt(...)` + hex-float literals.
- Status/metadata tags include:
  - `xfail:ibm128-libgcc`
  - `xfail-rounding:ibm128-libgcc`
  - `missing-errno`
  - exception expectations like `inexact`, `overflow`, `underflow`, `errno-erange`, `errno-erange-ok`.
- Expected special outputs include signed zeros (`-0x0p+0`, `0x0p+0`) and `plus_infty`.

### Dependencies
- Depends on glibc/libm test harness semantics for:
  - rounding-mode control,
  - FP exception flag checking,
  - `errno` behavior checks.
- Cross-toolchain dependency is explicit via `ibm128-libgcc` expected failures.
- Architecture-dependent long double behavior is baked into `intel96` / `m68k96` / `ibm128` expectations.

### Integration role
This file acts as a **golden reference** used by automated math tests to validate `fma` behavior across ABIs and rounding modes, including documented known failures.

### Risks / caveats
- Large generated baseline is hard to review manually; accidental edits are high risk.
- `xfail` entries can hide real regressions if stale.
- `missing-errno` markers indicate environment/toolchain variance; strict pass/fail interpretation must respect these tags.
- This is only chunk `00001/00023`; coverage conclusions are incomplete from this partial view.

### Study notes
- Treat as data, not implementation logic.
- Useful first-pass parser keys: function name, rounding mode, format, expected value, diagnostic tags.
- High-value audit area: consistency of `xfail` and `errno` annotations for `ibm128` and overflow/underflow boundaries.

### Chunk 2: `chunk-f5226a69f103-00002-of-00023`

## CHUNK `chunk-f5226a69f103-00002-of-00023`  
**Source:** `sources/base-system/glibc/math/auto-libm-test-out-narrow-fma` (partial view)

### Purpose
This chunk is an auto-generated expected-results dataset for `fma` narrow/libm tests, focused on extreme underflow/subnormal boundaries and rounding/errno behavior across floating formats.

### Important Symbols / Configuration Seen
- Operation key: `fma`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
- Type variants: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
- Input encoding pattern: `arg_fmt(...)` plus hex-float literals (e.g. `0x4p-1024`)
- Status annotations:
  - `inexact`, `underflow`
  - `errno-erange`, `errno-erange-ok`
  - `xfail:ibm128-libgcc`
  - scenario markers like `missing-errno` (e.g. `fma min -min 0 missing-errno`)

### Dependencies (Implied by Data Format)
- glibc/libm test harness that parses this text format.
- IEEE-754 behavior for rounding, subnormals, signed zero, and exception signaling.
- Toolchain/runtime behavior for specific formats, especially `ibm128` via `libgcc` (explicit xfail tagging).

### Integration Role
This file acts as a golden-output oracle for cross-format `fma` correctness and conformance checks, including architecture/toolchain-specific expectation management (`xfail`) in CI/test runs.

### Risks / Hotspots
- Very high brittleness to backend/toolchain changes near denormal boundaries.
- `ibm128` expected-failure lines indicate known divergence; easy to misread as regressions.
- `missing-errno` markers suggest historical or platform-specific errno inconsistencies.
- Massive repetitive matrix makes manual diff/review error-prone.

### Study Notes
- Read each line as:  
  `= fma <rounding> <type>:<args> : <expected_result> : <expected_flags>`
- Focus analysis on:
  - differences between rounding modes at the same input triple,
  - signed-zero outcomes (`-0x0p+0` vs `0x0p+0`),
  - where `errno-erange` is required vs merely tolerated (`errno-erange-ok`),
  - all `xfail:ibm128-libgcc` occurrences as compatibility exceptions, not immediate failures.

### Chunk 3: `chunk-f5226a69f103-00003-of-00023`

## Chunk Notes: `sources/base-system/glibc/math/auto-libm-test-out-narrow-fma` (chunk `f5226a69f103-00003-of-00023`)

### Purpose
This chunk is generated `libm` conformance output for **`fma` narrow/edge-case behavior**, focused on extreme exponent ranges where results hit **underflow/overflow boundaries**, rounding-mode differences, signed zero handling, and errno/exception expectations.

### Important symbols / configuration in the data
- Test record shape: `= fma <rounding> <format>:arg_fmt(...) <x> <y> <z> : <expected> : <flags>`
- Rounding modes exercised: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats covered per case: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status annotations: `inexact`, `underflow`, `overflow`, `errno-erange`, `errno-erange-ok`, `missing-errno`.
- Platform expectation gating: frequent `xfail:ibm128-libgcc`.
- Special outcomes include `plus_infty`, `0x0p+0`, `-0x0p+0`, and minimal subnormal-like magnitudes.

### Dependencies / external coupling
- Depends on glibc math test generation + parser conventions (`arg_fmt`, per-line expected flags).
- Depends on runtime/toolchain FP implementation details (especially `ibm128` via `libgcc`).
- Depends on correct rounding-mode control and errno/FP exception semantics in the C library + architecture ABI.

### Integration role
This output is a golden-result artifact used by glibc test harness logic to validate `fma` correctness across architectures and formats, including expected known failures and errno-policy tolerance.

### Risks / notable issues seen in this chunk
- Very high fragility to platform/toolchain variance (many `xfail:ibm128-libgcc` lines).
- Ambiguity around errno policy (`errno-erange` vs `errno-erange-ok` vs `missing-errno`) can cause noisy regressions.
- Signed-zero and directed-rounding cases are dense and easy to mis-handle in implementation.
- This is a partial chunk, so pass/fail summary context is missing; only per-case expectations are visible.

### Study notes
- This section heavily stresses:
1. **tiny × tiny ± zero** underflow behavior (including signed-zero directionality),
2. **max × max + tiny** overflow transitions under each rounding mode,
3. cross-format discrepancies in representable boundary results.
- Good audit targets: `ibm128` handling, errno reporting path, and rounding-mode-sensitive zero/subnormal outputs.

### Chunk 4: `chunk-f5226a69f103-00004-of-00023`

## `sources/base-system/glibc/math/auto-libm-test-out-narrow-fma` (chunk `f5226a69f103-00004-of-00023`)

### Purpose
This chunk is an auto-generated expected-results table for `fma` narrow-path libm tests, focused on extreme-magnitude cases that trigger overflow/rounding edge behavior across multiple floating-point formats.

### Important symbols / configuration seen
- Operation variants: `fma` with rounding modes `downward`, `tonearest`, `towardzero`, `upward`.
- Format tags: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Case descriptor: `arg_fmt(...)` tuples (format-parameter metadata used by generator).
- Result/status tokens:
  - Values (`plus_infty`, finite hex FP literals).
  - Exceptions/errno expectations: `inexact`, `overflow`, `errno-erange`, `errno-erange-ok`.
  - Expected failures: `xfail:ibm128-libgcc`.

### Dependencies and coupling
- Depends on glibc libm test harness/parser that understands this line format.
- Coupled to architecture-specific floating formats and libgcc/libm backend behavior (especially `ibm128`).
- Uses C99 hex-float textual encoding conventions as stable oracle data.

### Integration role
- Acts as a baseline oracle for regression tests of `fma` correctness and exception signaling.
- Validates cross-target consistency for rounding-direction outcomes near overflow boundaries.
- Encodes known platform/toolchain deviations via `xfail` rather than failing the whole suite.

### Risks / hotspots
- Large textual oracle is brittle: formatting/parser drift can cause noisy failures.
- `xfail:ibm128-libgcc` is pervasive here; real regressions can hide behind expected-failure buckets.
- Heavy dependence on errno/exception details (`ERANGE`, overflow, inexact) means small runtime/toolchain changes can flip expected outcomes.
- Architecture-specific long-double variants (`intel96`, `m68k96`, `ibm128`) increase maintenance complexity.

### Study notes
- Dominant pattern: near-max operands (e.g., exponents around `+1020`, `+16380`) combined with tiny addends (`0x4p-128`, `0x4p-1024`, `0x4p-16384`, `0x8p-972`) to stress narrow rounding after huge products.
- Repeated behavior: `tonearest`/`upward` often expect `plus_infty`, while `downward`/`towardzero` often expect maximal finite values for the destination format.
- This chunk is primarily overflow-matrix coverage, not special-value (`NaN`/`Inf` input) semantics coverage.

### Chunk 5: `chunk-f5226a69f103-00005-of-00023`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-narrow-fma` (chunk `f5226a69f103-00005-of-00023`)

- **Purpose**
  - This chunk is generated test output/baseline data for `fma` in glibc libm, focused on **narrowing/overflow-edge** behavior across floating-point formats and rounding modes.
  - It records expected result classes and exception/errno expectations, not implementation code.

- **Important symbols/configuration visible**
  - Operation key: `= fma ...`
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP format targets: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Case descriptor pattern: `arg_fmt(...) <a> <b> <c> : <expected> : <flags>`
  - Frequent expected flags: `inexact`, `overflow`, `errno-erange`, `errno-erange-ok`.
  - Compatibility marker: `xfail:ibm128-libgcc` (known expected failures on IBM 128 via libgcc path).
  - Special outcome tokens: `plus_infty`, finite max-like hex values.
  - Scenario label appears in this chunk: `fma max max -min missing-errno`.

- **Dependencies and assumptions**
  - Depends on glibc math test harness conventions for parsing/validating these lines.
  - Depends on platform/compiler floating-point ABI details (especially long double variants and `ibm128` behavior).
  - Depends on IEEE-754 rounding mode control and exception signaling semantics (`fenv`, `errno` policy).

- **Integration role**
  - Acts as a golden-output artifact for regression testing of `fma` behavior.
  - Encodes cross-format expectations so CI/test runs can detect behavior drift in rounding, overflow handling, or errno signaling.

- **Risks / review focus**
  - `xfail:ibm128-libgcc` can hide real regressions if not periodically revalidated.
  - `errno-erange-ok` vs `errno-erange` distinctions are subtle and easy to break during libm/runtime changes.
  - Architecture-specific formats (`intel96`, `m68k96`, `ibm128`) increase nondeterminism risk across toolchains.
  - Large generated baselines are hard to diff manually; accidental churn can be noisy.

- **Study notes**
  - This slice is dominated by **max*max ± tiny** and similar near-overflow inputs, showing how results differ by rounding mode and destination format.
  - Repeated pattern: narrower formats overflow to `plus_infty`, while some wider formats retain finite edge values with `inexact`.
  - Good follow-up is to map one line family across all formats/rounding modes to understand intended monotonicity and errno policy.

### Chunk 6: `chunk-f5226a69f103-00006-of-00023`

### `sources/base-system/glibc/math/auto-libm-test-out-narrow-fma` (chunk `f5226a69f103-00006-of-00023`)

**Purpose**
- Auto-generated expected-results table for `fma` tests, specifically “narrow-fma” behavior under extreme magnitude inputs.
- This chunk is dominated by overflow-boundary scenarios and rounding/errno verification.

**Important symbols / configuration seen**
- Operation/rounding variants: `fma downward`, `tonearest`, `towardzero`, `upward`.
- Argument metadata: `arg_fmt(...)` tuples (precision/exponent-format descriptors for the case generator).
- Float families: `binary32`, `binary64`, `binary128`, `intel96`, `m68k96`, `ibm128`.
- Outcome/status markers:
  - Result literals (`plus_infty`, max finite hex values like `0xf...p+16380`, etc.)
  - Flags/errno expectations: `inexact`, `overflow`, `errno-erange`, `errno-erange-ok`
  - Known expected failures: `xfail:ibm128-libgcc`.

**Dependencies implied**
- `glibc` libm test harness and its result parser format.
- IEEE-754 rounding-mode control and exception/flag observation.
- `errno` behavior validation (`ERANGE`) in overflow paths.
- `ibm128` path depends on `libgcc` behavior (explicitly encoded by `xfail:ibm128-libgcc`).

**Integration role**
- Serves as a golden-output artifact consumed by automated math regression tests.
- Encodes per-format, per-rounding expected outcomes so platform/libm changes can be detected deterministically.

**Risks**
- Highly platform/toolchain sensitive: extended precision (`intel96`/`m68k96`) and `ibm128` differences can cause noisy diffs.
- `xfail` entries may hide real regressions if not periodically revalidated.
- Large repetitive tables are hard to review manually; parser/format drift could silently break comparisons.

**Study notes**
- This chunk emphasizes edge exponents (`+1020`, `+16380`, `+2044`, tiny negatives like `-0x4p-16384`) to stress overflow boundaries.
- Common pattern: directed rounding (`downward`/`towardzero`) yields max finite, while `tonearest`/`upward` often yields `plus_infty` with `overflow` + `ERANGE`.
- Some extended-precision cases produce finite high-exponent inexact results (no overflow), highlighting format-specific dynamic range behavior.

### Chunk 7: `chunk-f5226a69f103-00007-of-00023`

## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-narrow-fma` (chunk-f5226a69f103-00007-of-00023)

### Purpose
This chunk is generated expected-output data for glibc `fma` narrow tests, focused on extreme-magnitude operands where overflow/rounding/`errno` behavior is sensitive.

### Important symbols / configuration seen
- Test record shape:  
  `= fma <rounding> <type>:arg_fmt(...) <x> <y> <z> : <expected> : <flags>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- FP targets covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Frequent status tokens:
  - `inexact`, `overflow`
  - `errno-erange`, `errno-erange-ok`
  - `plus_infty` / `minus_infty`
  - `xfail:ibm128-libgcc` (known expected failure bucket)

### Dependencies and assumptions
- Depends on glibc libm test harness parsing this textual format.
- Depends on IEEE-754 rounding behavior and per-format range/precision differences.
- Depends on platform long-double ABI variants (`intel96`, `m68k96`, `ibm128`, `binary128`) and `libgcc` behavior (notably IBM 128-bit xfails).
- Depends on `errno`/`ERANGE` policy checks for overflow paths.

### Integration role
- Acts as a golden baseline for regression testing `fma` conformance.
- Encodes per-format/per-rounding expected values and exception flags, allowing architecture-specific validation in CI/build test runs.

### Risks / notable findings in this chunk
- High brittleness: tiny numeric/rounding changes can flip exact hex results or `errno` expectations.
- Cross-ABI divergence is intentional but easy to misread as regressions.
- `xfail:ibm128-libgcc` lines mark known unresolved behavior; accidental removal/reclassification can create false failures.
- Includes “missing-errno” section labels, indicating targeted checks where errno behavior has historically been inconsistent.

### Study notes
- Most entries here are overflow-edge stress cases with very large multiplicands and tiny addends/subtrahends.
- Pattern to verify quickly:
  - `tonearest/upward` often -> infinity on overflow cases.
  - `towardzero/downward` may clamp to max finite for positive overflow (or analog for negative).
- `intel96/m68k96` frequently show finite extended-range results where `binary32/64` overflow, reflecting wider exponent range in extended precision.

### Chunk 8: `chunk-f5226a69f103-00008-of-00023`

## `sources/base-system/glibc/math/auto-libm-test-out-narrow-fma` (chunk `f5226a69f103-00008-of-00023`)

- **Purpose**
  - This chunk is generated **expected-output data** for `fma` narrow libm tests, not implementation code.
  - It encodes oracle results for many `(a * b + c)` cases under multiple FP formats and rounding modes.

- **Important symbols / configuration visible**
  - Record shape:  
    - `= fma <rounding> <format>:arg_fmt(...) <a> <b> <c> : <expected> : <flags>`
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - Formats under test: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status/exception tags: `inexact`, `overflow`, `errno-erange`, `errno-erange-ok`, `minus_infty`.
  - Known expected failures are explicitly marked, mainly `xfail:ibm128-libgcc`.

- **Dependencies / assumptions**
  - Consumed by glibc libm test harness/parser for auto-generated result comparison.
  - Depends on platform FP format semantics (especially long double variants) and rounding-mode behavior.
  - Depends on known toolchain behavior for `ibm128` + `libgcc` (xfail expectations).

- **Integration role**
  - Acts as a regression baseline in glibc math testing: runtime results are checked against these exact per-format expectations.
  - Captures cross-architecture divergences intentionally (e.g., finite huge values vs `minus_infty`) so CI can distinguish expected ABI/format differences from bugs.

- **Risks / maintenance concerns**
  - Very brittle to FP semantic/toolchain changes; stale baselines can produce large false-positive diffs.
  - Heavy repetition makes manual review difficult; accidental generator regressions may be hard to spot.
  - `xfail` entries can hide real regressions if not periodically revalidated.
  - Chunk ends mid-record, confirming this is only a partial window and not sufficient for whole-file conclusions.

- **Study notes**
  - This slice is dominated by **overflow-boundary stress cases**: huge magnitudes with tiny addends, across exponent/significand combinations in `arg_fmt(...)`.
  - Clear pattern: narrower formats (`binary32/64`) frequently expect `minus_infty` + overflow flags, while wider-exponent formats (`intel96/m68k96/binary128`) often retain finite large negatives with `inexact`.
  - Useful follow-up: inspect adjacent chunks for underflow/subnormal/NaN sections to complete behavior coverage map.

### Chunk 9: `chunk-f5226a69f103-00009-of-00023`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-narrow-fma` (`chunk-f5226a69f103-00009-of-00023`)

- **Purpose**: This chunk is generated expected-output data for glibc `libm` `fma` conformance tests in the “narrow” test set, focused on extreme-value behavior (mostly overflow/inexact paths).
- **Observed structure**: Line-oriented records like `= fma <rounding> <format>:arg_fmt(...) <x> <y> <z> : <result> : <flags/status>`. It is a dense cross-product over rounding modes and floating formats.
- **Important symbols/config tokens**: `downward`, `tonearest`, `towardzero`, `upward`; formats `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`; status tokens `minus_infty`, `inexact`, `overflow`, `errno-erange`, `errno-erange-ok`, `xfail:ibm128-libgcc`, `missing-errno`.
- **Numerical patterns in this chunk**: Repeated max/near-max magnitudes (`0xf.ffff...p+...`), negative counterparts, and tiny addends (`0x4p-...`, `0x2p-...`, `0x8p-...`) to force rounding-direction-sensitive overflow boundaries and errno behavior.
- **Dependency signals**: Expected results vary by FP ABI/format; `xfail:ibm128-libgcc` shows known toolchain/runtime dependency (libgcc for IBM 128-bit long double path). This file is tightly coupled to platform-specific floating-point semantics.
- **Integration role**: Acts as a golden-output oracle consumed by glibc math test harness; regressions are detected by diffing runtime test output against these lines.
- **Risks**: High fragility to toolchain/ABI/rounding-env differences; stale `xfail` annotations can mask fixes/regressions; errno expectations (`missing-errno` section) indicate historically tricky compliance behavior.
- **Study notes**: Treat this as generated reference data, not hand-maintained logic. For analysis, group failures first by `(format, rounding)` and then by status deltas (`overflow`, `errno`, `xfail`) rather than by individual numeric literals.

### Chunk 10: `chunk-f5226a69f103-00010-of-00023`

### `sources/base-system/glibc/math/auto-libm-test-out-narrow-fma` (chunk `f5226a69f103-00010-of-00023`)

- **Purpose**: Generated oracle/output data for glibc `libm` narrow-`fma` testing. This chunk is a dense matrix of expected `fma` outcomes under extreme exponent/precision combinations.
- **Important symbols/configuration**:
  - Test op tags: `fma downward`, `tonearest`, `towardzero`, `upward` (IEEE-754 rounding modes).
  - Format tags: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Parameter marker: `arg_fmt(...)` appears to encode source/target format bounds and precision for each test family.
  - Expected status markers: `inexact`, `overflow`, `errno-erange`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.
  - Result forms include finite hex floats and `minus_infty`, with rounding-mode-dependent differences.
- **Dependencies implied by data**:
  - glibc `libm` test harness/parser for this line format.
  - IEEE-754 exception/rounding behavior.
  - Platform ABI differences for extended/quad types (`intel96`, `m68k96`, `ibm128`).
  - Toolchain/runtime behavior for `ibm128` (explicitly tied to `libgcc` via `xfail`).
- **Integration role**:
  - Acts as reference output used by automated math regression tests; validates both numeric result and side effects (`errno` + FP exceptions) across architectures and rounding modes.
- **Risks / fragility**:
  - Text-oracle brittleness: tiny backend/runtime changes can cause large diff churn.
  - `xfail:ibm128-libgcc` can mask real regressions if expectation scope drifts.
  - Cross-platform variance in `errno`/exception handling may cause intermittent failures if environment assumptions change.
  - File size and combinatorial coverage make manual review difficult.
- **Study notes**:
  - This chunk focuses heavily on overflow-edge cases with very large-magnitude negative products plus tiny addends/subtrahends.
  - Clear pattern: directed rounding changes boundary outputs (`minus_infty` vs largest finite negative), while `inexact` is nearly universal.
  - The repeated cartesian sweep across format families suggests generator-driven completeness rather than hand-curated cases.

### Chunk 11: `chunk-f5226a69f103-00011-of-00023`

### CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-narrow-fma` (chunk-f5226a69f103-00011-of-00023)

**Purpose**
- This chunk is auto-generated expected-output data for `fma` narrow-result tests in glibc libm.
- It enumerates many edge-case triples (`a`, `b`, `c`) near extreme exponents and records expected value + exception/errno behavior per rounding mode and target FP format.

**Important symbols / configuration visible**
- Test record shape:  
  `= fma <rounding> <type>:arg_fmt(...) <a> <b> <c> : <result> : <flags...>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Target formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status/flags tokens: `minus_infty`, `inexact`, `overflow`, `errno-erange`, `errno-erange-ok`.
- Known expected failures: `xfail:ibm128-libgcc` appears repeatedly (especially overflow/errno-sensitive rows on IBM 128-bit path).

**Dependencies and assumptions**
- Depends on IEEE-754 rounding/exception semantics and fenv behavior.
- Depends on libc/libm `errno` policy for overflow (`ERANGE`).
- Depends on platform/backend implementation quality (notably `ibm128` via libgcc path).

**Integration role**
- Acts as a golden-output fixture for automated libm conformance regression tests.
- Validates cross-format consistency and architecture-specific behavior in overflow/narrowing boundaries.
- XFAIL annotations prevent known backend deviations from breaking full test runs while still tracking them.

**Risks / maintenance concerns**
- High churn/noise: very large generated matrix; small semantic changes can create massive diffs.
- XFAIL masking risk: persistent `ibm128-libgcc` expected failures may hide regressions if not periodically revalidated.
- Portability sensitivity: results differ by format width (e.g., some `intel96/m68k96/binary128` rows stay finite with `inexact` instead of overflow).

**Study notes**
- Treat this as data, not hand-edited logic.
- For analysis, group by `arg_fmt(...)` and compare across rounding modes/types to spot true semantic deltas.
- The chunk is a partial slice (starts/ends mid-stream), so any conclusions about full coverage or completeness must be deferred to whole-file context.

### Chunk 12: `chunk-f5226a69f103-00012-of-00023`

## `sources/base-system/glibc/math/auto-libm-test-out-narrow-fma` (chunk `f5226a69f103-00012-of-00023`)

- **Purpose:** This chunk is generated expected-output data for glibc `fma` narrow/edge-case tests, not implementation code. It encodes exact expected numeric results plus exception/`errno` behavior.
- **What it covers here:** Dense overflow-boundary cases with very large-magnitude operands and tiny addends across many format combinations, with all rounding modes.
- **Important symbols/fields:**
  - `= fma <rounding> <type>:arg_fmt(...) <x> <y> <z> : <result> : <flags>`
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - Types: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Flags/tags: `inexact`, `overflow`, `errno-erange`, `errno-erange-ok`, `minus_infty`, `xfail:ibm128-libgcc`.
  - Scenario label appears in-stream (example): `fma -max max min missing-errno`.
- **Configuration signal:** `arg_fmt(...)` tuples vary (`24/53/64/113` precision families and exponent bounds), showing cross-format narrowing/widening expectations and architecture-specific long-double models.
- **Behavioral pattern in this chunk:**
  - Many negative-overflow tests expect `minus_infty` under some rounding modes.
  - `towardzero`/`upward` often expect largest finite negative instead of infinity.
  - Extended formats (`intel96`, `m68k96`, `binary128`) often avoid overflow where narrower targets do overflow, but still report `inexact`.
- **Dependencies implied:** glibc math test generator/harness, IEEE-754 rounding environment, per-arch floating ABI, and libgcc behavior for `ibm128` (explicitly acknowledged by `xfail` tags).
- **Integration role:** Acts as a golden baseline consumed by automated libm tests; CI compares runtime results/flags to these lines to catch regressions in `fma`, exception signaling, or format-specific handling.
- **Risks/maintenance concerns:**
  - Extremely large autogenerated corpus is hard to review manually.
  - Toolchain/ABI variance can cause noisy failures, especially around `ibm128` (`xfail` indicates known instability).
  - Exception semantics (`errno-erange` vs `errno-erange-ok`) are subtle; accidental regeneration with different toolchain settings can mask real regressions.
- **Study notes:**
  - Treat as data spec: parse by row shape and flag sets, not by eyeballing full numeric literals.
  - Focus first on per-rounding deltas and `xfail` islands to understand portability constraints.
  - This chunk is partial (ends mid-token), so completeness checks should reference adjacent chunks before concluding on any single scenario family.

### Chunk 13: `chunk-f5226a69f103-00013-of-00023`

## `sources/base-system/glibc/math/auto-libm-test-out-narrow-fma` (chunk `f5226a69f103-00013-of-00023`)

- **Purpose**
  - This chunk is an auto-generated expected-results table for `fma` narrow/rounding behavior, not implementation code.
  - It encodes how `fma` should behave under extreme-magnitude inputs, especially overflow edges and rounding-mode differences.

- **Important symbols / structure**
  - Record shape is consistently:  
    `= fma <rounding> <format>:arg_fmt(...) <a> <b> <c> : <expected> : <flags/status>`
  - Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
  - Formats covered repeatedly: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status markers seen: `inexact`, `overflow`, `errno-erange`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.
  - Sentinel expected value `minus_infty` appears heavily for overflow-to-infinity paths.

- **Configuration and behavior patterns**
  - `arg_fmt(...)` tuples vary (e.g., `(16383,64,-1022,64)`, `(1023,53,-126,106)`), indicating multiple source/target precision-exponent regimes are tested.
  - For many `binary32`/`binary64` cases: `downward`/`tonearest` overflow to `minus_infty`, while `towardzero`/`upward` clamp to largest finite negative values.
  - `ibm128` has systematic expected failures tagged `xfail:ibm128-libgcc`, especially around overflow/errno handling.
  - `intel96`/`m68k96` sometimes produce large finite outputs where `binary32`/`binary64` overflow, showing extended-range behavior differences.

- **Dependencies / integration role**
  - Depends on glibc libm test harness parsing this textual oracle format.
  - Integrates with architecture/ABI-specific expectation logic (`xfail` annotations) for CI/test gating across floating-point backends.
  - Serves as a regression baseline for `fma` exception semantics (`FE_OVERFLOW`/`inexact` and `errno` expectations).

- **Risks**
  - High brittleness: tiny backend/compiler/libgcc differences can change last bits, exception flags, or errno behavior.
  - `errno-erange-ok` vs `errno-erange` expectations can drift with platform math-errno policy changes.
  - Large repeated matrix increases maintenance burden and risk of stale `xfail` entries masking real fixes/regressions.

- **Study notes**
  - Focus review on transitions where expected output flips between `minus_infty` and max-finite negative values by rounding mode.
  - Track `ibm128-libgcc` xfails separately; they are likely known portability debt rather than immediate regressions.
  - Compare `arg_fmt` regimes around exponent limits (`-1022`, `-16382`, `-16383`) to understand overflow boundary coverage.

### Chunk 14: `chunk-f5226a69f103-00014-of-00023`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-narrow-fma` (chunk `f5226a69f103-00014-of-00023`)

- **Purpose**
  - This chunk is generated expected-output data for `fma` narrow/edge tests in glibc `libm`, not implementation code.
  - It records expected results and exception behavior for extreme-value fused multiply-add cases, especially overflow-boundary behavior.

- **Important symbols/config markers in this chunk**
  - Test shape: `= fma <rounding> <type>:arg_fmt(...) <x> <y> <z> : <result> : <flags...>`
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Expected status tokens: `minus_infty`, `inexact`, `overflow`, `errno-erange`, `errno-erange-ok`.
  - Known expected failures: `xfail:ibm128-libgcc`.
  - Scenario tag present in chunk: `fma -max max -min missing-errno` (focuses on overflow + errno behavior around max/min combinations).

- **Dependencies implied**
  - Glibc libm test harness that parses this line protocol.
  - IEEE-754 rounding/exception machinery and `fenv` behavior.
  - Platform-specific long-double/quad formats.
  - `libgcc` behavior for `ibm128` paths (explicitly marked with xfail expectations).

- **Integration role**
  - Acts as oracle data for regression tests: runtime `fma` results/flags are compared against these exact expectations per type and rounding mode.
  - Encodes architecture/toolchain-specific allowances (notably `ibm128-libgcc`) so CI can distinguish expected divergence vs regressions.

- **Risks / review focus**
  - High brittleness: tiny numeric/rounding deltas or exception-flag differences will fail comparisons.
  - `xfail` entries can mask real regressions if scope drifts or libgcc behavior changes.
  - Environment sensitivity: rounding mode, errno handling, and floating exception state must be controlled strictly.
  - Large generated file size increases maintenance and review difficulty; accidental edits are hard to detect semantically.

- **Study notes**
  - Most rows in this chunk target overflow-adjacent negative products, with rounding-mode-dependent saturation (`minus_infty` vs finite max-like values).
  - `binary32/64` often report overflow + `errno-erange`; extended formats sometimes remain finite for analogous inputs.
  - `ibm128` is repeatedly special-cased; treat those entries as compatibility expectations, not universal IEEE behavior.

### Chunk 15: `chunk-f5226a69f103-00015-of-00023`

### `sources/base-system/glibc/math/auto-libm-test-out-narrow-fma` (chunk `f5226a69f103-00015-of-00023`)

**Purpose**
- This chunk is an auto-generated expected-results corpus for `fma` narrow/overflow behavior in glibc libm tests.
- It encodes oracle outputs for many type/rounding combinations, especially overflow-edge inputs and errno/exception expectations.

**Important symbols / configuration visible in chunk**
- Operation and rounding modes: `fma`, `downward`, `tonearest`, `towardzero`, `upward`.
- Type targets: `binary32`, `binary64`, `binary128`, `intel96`, `m68k96`, `ibm128`.
- Case descriptor: `arg_fmt(...)` tuples (appears to encode exponent/significand-range setup for generated test vectors).
- Expected result markers: finite hex FP values, `minus_infty`.
- Exception/errno annotations: `inexact`, `overflow`, `errno-erange`, `errno-erange-ok`.
- Expected failure tags: repeated `xfail:ibm128-libgcc`.

**Dependencies**
- Depends on libm `fma` implementations per floating type and platform ABI.
- Depends on runtime floating-point environment handling (rounding mode + exceptions).
- Depends on errno semantics (`ERANGE`) and on toolchain/runtime combos (notably `ibm128` via libgcc, per `xfail` tags).

**Integration role**
- Serves as golden output input for glibc’s automated math test harness.
- Validates cross-architecture consistency and intentional differences (including known-failing `xfail` paths).
- Helps detect regressions in overflow handling, rounding-direction correctness, and errno/flag reporting.

**Risks / maintenance concerns**
- Highly repetitive generated data is hard to review manually; small regressions can hide in noise.
- `xfail:ibm128-libgcc` can become stale (either masking fixed bugs or missing new regressions).
- Architecture-specific extended formats (`intel96`, `m68k96`) diverge from binary32/64 overflow behavior in some cases, increasing portability/debug complexity.
- Strict errno/exception expectations are sensitive to compiler/libm changes and FENV behavior.

**Study notes**
- Read each line as: `operation + rounding + target-format + args -> expected result -> expected flags/status`.
- In most visible cases, `binary32/64` overflow to `minus_infty` (for negative products) under downward/tonearest; towardzero/upward often clamp to max finite negative.
- Later visible cases show `intel96/m68k96/binary128` producing large finite results where narrower formats overflow, highlighting precision/range effects.
- Chunk is a partial slice (ends mid-line), so interpretation should be limited to observed patterns only.

### Chunk 16: `chunk-f5226a69f103-00016-of-00023`

### CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-narrow-fma` (bytes `3932160-4194304`)

**Purpose**
- This chunk is generated test output for `fma` in libm, focused on **narrowing/overflow edge cases**.
- It records expected per-case outcomes across rounding modes, floating formats, and ABI-specific long-double variants.

**Important symbols / configuration visible**
- Case record format: `= fma <rounding> <format>:arg_fmt(...) <a> <b> <c> : <expected> : <flags>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats covered repeatedly: `binary32`, `binary64`, `binary128`, `intel96`, `m68k96`, `ibm128`.
- Outcome/flag tokens: `inexact`, `overflow`, `errno-erange`, `errno-erange-ok`, `plus_infty`, `minus_infty`.
- Known expected failures explicitly marked: `xfail:ibm128-libgcc`.
- Scenario marker appears in this chunk: `fma -max -max min missing-errno`.

**Dependencies**
- Depends on libc/libm floating-point exception + errno behavior.
- Depends on target-specific FP formats and compiler/runtime support (notably `ibm128` via `libgcc`).
- Depends on test harness/parser that interprets this line-oriented expected-output grammar.

**Integration role**
- Serves as a golden-output artifact for automated libm conformance/regression tests.
- Encodes platform- and rounding-specific expected behavior for overflow boundaries and tiny addends.
- Provides baseline for detecting behavioral drift in `fma` implementation, errno handling, and exception signaling.

**Risks / maintenance concerns**
- Very large, repetitive generated output; manual review is error-prone.
- Platform-conditioned expectations (`xfail`) can mask real regressions if stale.
- Subtle differences between `errno-erange` vs `errno-erange-ok` indicate fragile portability points.
- Any parser/tooling consuming this format must handle extreme numeric literals and many near-duplicate rows reliably.

**Study notes**
- This chunk is dominated by overflow-threshold tests around max-magnitude operands and tiny third terms (`c`) near subnormal scales.
- Cross-format contrast is key: same logical case yields finite max, infinities, or different errno expectations depending on format/rounding.
- `ibm128` behavior is a recurring outlier; treat its `xfail` lines as known compatibility debt rather than generic failures.

### Chunk 17: `chunk-f5226a69f103-00017-of-00023`

## CHUNK Research Notes: `sources/base-system/glibc/math/auto-libm-test-out-narrow-fma` (chunk `f5226a69f103-00017-of-00023`)

- **Purpose**
  - This chunk is generated test-output data for `fma` (fused multiply-add) in glibc’s libm test suite, focused on **narrowing/format-conversion behavior under extreme overflow cases**.
  - It records expected outcomes for many `(a, b, c)` inputs near max finite values, with tiny addends, across rounding modes and target floating-point formats.

- **Important symbols / structure in this chunk**
  - `= fma <rounding> <format>:arg_fmt(...) <a> <b> <c> : <expected> : <flags...>`
  - Rounding modes present: `downward`, `tonearest`, `towardzero`, `upward`.
  - Target/result formats repeatedly covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Key outcome tokens: `plus_infty`, finite saturated max values, `inexact`, `overflow`, `errno-erange`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.

- **Configuration/behavior captured**
  - `arg_fmt(...)` varies exponent/significand settings, showing matrix-style coverage of source precision vs destination precision/range.
  - For many cases:
    - `tonearest`/`upward` expect `plus_infty` with overflow+ERANGE.
    - `downward`/`towardzero` expect largest finite representable value for that format.
  - `ibm128` lines frequently carry expected-failure markers (`xfail:ibm128-libgcc`), documenting known toolchain/runtime limitations.

- **Dependencies implied**
  - glibc libm test harness/parser that consumes this canonical output format.
  - Platform FP implementations and long-double ABI variants (`intel96`, `m68k96`, `ibm128`, `binary128`).
  - `libgcc` behavior for `ibm128` paths (explicitly called out by xfail tags).
  - IEEE-754 rounding mode handling and errno signaling semantics.

- **Integration role**
  - Acts as a **golden expected-results artifact** used by automated tests to validate libm `fma` correctness and exception behavior across architectures/ABIs.
  - Provides regression coverage for subtle differences in rounding direction, overflow handling, and errno policy.

- **Risks / maintenance concerns**
  - Very high volume and repetition make manual review difficult; accidental corruption is hard to spot.
  - `xfail` entries can hide real regressions if underlying toolchain behavior improves or changes.
  - Cross-arch sensitivity: changes in long-double ABI/runtime may require broad baseline regeneration.
  - Chunk ends mid-record (`= fma downward i...`), so this slice is incomplete by itself and should not be interpreted as standalone complete cases.

- **Study notes**
  - Treat this as **data, not algorithmic source**.
  - Best reading strategy: sample by format+rounding and verify invariant patterns (infinity vs max-finite, flags, errno).
  - Pay special attention to transitions where expected result flips between finite max and `plus_infty`; those define rounding-boundary behavior.

### Chunk 18: `chunk-f5226a69f103-00018-of-00023`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-narrow-fma` (chunk `f5226a69f103-00018-of-00023`)

### Purpose
This chunk is a generated expected-results matrix for **narrowing `fma`** tests, not hand-written implementation code.  
It enumerates expected outputs and status flags across rounding modes and FP formats for edge cases near overflow limits.

### Important symbols / configuration
- Record shape: `= fma <rounding> <format:arg_fmt(...)> <x> <y> <z> : <result> : <flags>`.
- Rounding modes in this chunk: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats repeatedly compared: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- `arg_fmt(...)` encodes argument-format requirements for narrowing tests (max exponent, leading ones, min exponent, max precision).
- Result/flag tokens seen heavily:
  - `plus_infty`
  - `inexact`, `overflow`
  - `errno-erange`, `errno-erange-ok`
  - `xfail:ibm128-libgcc`
  - `missing-errno` annotation marker line appears in this chunk.

### Dependencies
- Generated by glibc’s libm test generator (`gen-auto-libm-tests --narrow`) and consumed by libm test harness.
- Depends on platform FP format model and rounding behavior definitions.
- Behavior here also depends on libc/libgcc interaction for some `ibm128` paths (explicit `xfail:ibm128-libgcc` cases).

### Integration role
- Acts as a golden oracle for regression testing narrowing `fma` behavior.
- Verifies numeric result selection under each rounding mode and verifies/permits exception + `errno` behavior per test policy.
- Cross-format parallel entries let one input pattern validate multiple ABI/long-double representations.

### Risks / gotchas
- Very high-volume generated text: easy to miss meaningful regressions in noisy diffs.
- `xfail` lines can mask real regressions if stale.
- `*-ok` flags (`errno-erange-ok`) mean optional behavior; downstream readers must not over-interpret as strict pass/fail equality.
- This partial chunk starts/ends mid-stream, so conclusions must be limited to observed pattern families.

### Study notes
- Main pattern family here: products of near-maximum-magnitude negatives plus tiny negative addends, stressing overflow boundary and directed rounding.
- Repeatedly confirms IEEE-directed overflow behavior:
  - `tonearest`/`upward` often go to `plus_infty`.
  - `downward`/`towardzero` often clamp to largest finite value with overflow/inexact flags.
- Extended formats (`intel96`, `m68k96`, `binary128`) frequently show finite huge hex results where narrower formats overflow.
- `ibm128` cases are frequently marked expected-fail in this region, so they are a known weak spot worth focused follow-up.

Sources used:
- https://codebrowser.dev/glibc/glibc/math/gen-auto-libm-tests.c.html (format/flag semantics for auto-libm generated outputs and `arg_fmt` for narrow mode).

### Chunk 19: `chunk-f5226a69f103-00019-of-00023`

## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-narrow-fma` (chunk-f5226a69f103-00019-of-00023)

### Purpose
This chunk is generated **expected-output data** for glibc `fma` narrow tests, not implementation code. It enumerates how `fma(x,y,z)` should behave across rounding modes and floating-point formats for extreme-value inputs (near max finite, tiny addends, overflow boundaries).

### Important symbols / configuration patterns
- Record shape is consistent:
  `= fma <rounding> <format>:arg_fmt(...) <a> <b> <c> : <expected> : <exceptions/status>`
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats covered repeatedly: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Frequent status markers:
  - `inexact`
  - `overflow`
  - `errno-erange` / `errno-erange-ok`
  - `plus_infty`
  - `xfail:ibm128-libgcc` (known expected failures for IBM 128-bit path)

### Dependencies
- Consumed by glibc math test harness/parsers that compare runtime results to this oracle.
- Depends on target FP format behavior (especially long double variants: Intel 80-bit, m68k extended, IEEE quad, IBM double-double).
- Tied to libgcc/glibc interaction for `ibm128` handling (`xfail` annotations indicate known backend-specific divergence).

### Integration role
- Acts as a regression oracle for `fma` correctness under:
  - narrow/wide format interactions,
  - rounding-mode correctness,
  - overflow and errno semantics.
- Helps prevent silent behavior drift when changing libm, compiler, or target ABI settings.

### Risks / fragility
- Very high churn/noise: generated numeric tables are difficult to review manually.
- Architecture-specific expected differences (`xfail:ibm128-libgcc`) can mask new regressions if not periodically revalidated.
- Sensitive to toolchain/runtime changes (libgcc, FP environment, errno behavior).
- Parsing is strict; formatting changes can break test tooling even if semantics are unchanged.

### Study notes
- This chunk heavily stresses **near-overflow products** plus tiny negative addends (`-0x4p-...`, `-0x2p-...`, `-0x8p-...`), probing rounding-edge decisions.
- `binary32`/`binary64` frequently overflow to `plus_infty` in `tonearest/upward`, while `downward/towardzero` often clamp to max finite.
- Extended/quad formats (`intel96`, `m68k96`, `binary128`) often retain finite huge results where narrower types overflow.
- `arg_fmt(...)` parameter sets vary systematically; treat as generated test matrix dimensions rather than hand-authored constants.

### Chunk 20: `chunk-f5226a69f103-00020-of-00023`

### `sources/base-system/glibc/math/auto-libm-test-out-narrow-fma` (chunk `f5226a69f103-00020-of-00023`)

- **Purpose**: This chunk is generated test-output data for `fma` in glibc/libm, focused on *narrowing and boundary behavior* (overflow/underflow, rounding-mode differences, errno/exception signaling) across multiple floating-point formats.
- **Important symbols/config**:
  - `fma ...` lines define test inputs.
  - `= fma <rounding> <format>:arg_fmt(...) ... : <result> : <flags>` are expected outcomes.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Outcome/flags include `inexact`, `overflow`, `underflow`, `errno-erange`, `errno-erange-ok`, `underflow:before-rounding`, `plus_infty`, `minus_infty`, `xfail:ibm128-libgcc`, `missing-errno`, `missing-underflow:arg-ibm128`.
- **Dependencies inferred from content**:
  - glibc math test generator/harness and libm `fma` implementations.
  - Platform FP ABI/format behavior (x87-like 80-bit vs binary128 vs ibm128).
  - Toolchain/runtime behavior for `errno` and exception flags (notably `ibm128-libgcc` xfails).
- **Integration role**: Serves as a golden-output artifact for regression checks in glibc math tests; validates that each target format+rounding mode reports correct numeric result and status flags for hard edge cases.
- **Risks/instability points**:
  - Cross-arch/toolchain variance (especially `ibm128` and xfail-marked cases).
  - Fragility around `errno` and underflow timing (`before-rounding` vs after rounding).
  - Extremely large/small operands can expose backend-specific differences that look like regressions.
  - This is a partial chunk ending mid-record, so local interpretation must avoid assuming final-case completeness.
- **Study notes**:
  - Strong emphasis on overflow for huge products narrowed to `binary32/64`, while wider formats stay finite.
  - Many subnormal/near-zero cases probe signed-zero directionality and rounding boundaries.
  - `ibm128` repeatedly differs in expected signaling/result handling, explicitly quarantined with `xfail` and `missing-*` markers.

### Chunk 21: `chunk-f5226a69f103-00021-of-00023`

### CHUNK Research Notes — `auto-libm-test-out-narrow-fma`
File: [sources/base-system/glibc/math/auto-libm-test-out-narrow-fma](/home/sansha/Github/learn_archlinux/sources/base-system/glibc/math/auto-libm-test-out-narrow-fma)

- **Purpose (from this chunk):**  
  Generated oracle-style expectations for `fma` across many floating-point formats and rounding modes, especially edge cases near subnormal, underflow, overflow, and tie boundaries.

- **Important symbols / structure observed:**  
  - Case header lines like `fma <a> <b> <c> missing-errno`.  
  - Per-format expectation lines:
    - `= fma <rounding> <format>:arg_fmt(...) <args> : <expected> : <flags>`
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status/metadata markers: `inexact`, `underflow`, `overflow`, `underflow:before-rounding`, `errno-erange`, `errno-erange-ok`, `plus_infty`, `minus_infty`, `xfail:ibm128-libgcc`.

- **Configuration/behavior encoded in data:**  
  - `arg_fmt(...)` encodes exponent/precision shaping for test generation.  
  - Explicit per-rounding expected numeric result differences are captured (including signed zero behavior).  
  - Platform-specific allowances are embedded (`xfail:ibm128-libgcc`), indicating known backend/toolchain deviations.

- **Dependencies / coupling:**  
  - Coupled to libm `fma` semantics, IEEE-754 rounding behavior, exception/errno policy, and target FP ABI (`long double` variants).  
  - Depends on test harness parsing these line formats and comparing exact expected outputs/flags.

- **Integration role:**  
  Acts as a golden-output dataset for automated math regression tests; verifies consistency of `fma` behavior across architectures and precision families, including errno/exception expectations.

- **Risks / maintenance concerns:**  
  - Very brittle to formatting or policy changes (`errno`/exception handling).  
  - Large generated corpus is hard to review manually.  
  - `xfail` entries can hide real regressions if not periodically revalidated.  
  - Cross-platform divergence risk is high (notably `ibm128` and extended formats).

- **Study notes for next pass:**  
  - This chunk is dominated by boundary-condition sweeps (e.g., around `-1074`, `-16445`, `16383`, huge exponents).  
  - Strong sign-symmetry pattern: same magnitude cases repeated across sign permutations to validate directional rounding and signed-zero outcomes.  
  - Distinction between `underflow` and `underflow:before-rounding` is important for interpretation.  
  - Chunk ends mid-record (truncated line), so complete case context continues in adjacent chunk.

### Chunk 22: `chunk-f5226a69f103-00022-of-00023`

### Chunk Notes: `sources/base-system/glibc/math/auto-libm-test-out-narrow-fma` (chunk `f5226a69f103-00022-of-00023`)

- **Purpose**
  - This chunk is generated test output data for `fma` in glibc’s libm narrow test set.
  - It records expected/observed outcomes across rounding modes and floating formats, including exception/`errno` behavior.

- **Important symbols/configuration in this chunk**
  - Test case header pattern: `fma <x> <y> <z> ...` (often followed by `missing-errno`).
  - Per-result pattern: `= fma <rounding> <format>:arg_fmt(...) <x> <y> <z> : <result> : <status flags>`.
  - Rounding modes exercised: `downward`, `tonearest`, `towardzero`, `upward`.
  - Formats exercised: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status markers include `inexact`, `underflow`, `overflow`, `errno-erange`, `errno-erange-ok`, `underflow:before-rounding`.
  - Known expected-failure markers: `xfail:ibm128-libgcc`, `xfail-rounding:ibm128-libgcc`.

- **Dependencies**
  - Depends on the libm test harness/parser that understands this line grammar and compares flags/results.
  - Depends on platform floating-point behavior by ABI/format (notably `ibm128` via libgcc path).
  - Depends on C/POSIX floating exception and `errno` conventions (`ERANGE` cases are explicitly annotated).

- **Integration role**
  - Serves as a cross-format oracle/baseline for `fma` conformance at extreme exponents, subnormal boundaries, cancellation, and overflow edges.
  - Encodes architecture-specific expectations so regressions can be detected without treating known deviations (xfails) as hard failures.

- **Risks and fragility visible here**
  - Heavy architecture-conditional behavior (`ibm128` xfails, `underflow:before-rounding`) can drift as toolchains/runtime change.
  - Frequent `missing-errno` tags suggest sensitive errno-path validation; easy to regress in wrapper/compiler/libgcc interactions.
  - Very dense edge-case corpus increases maintenance cost and makes manual diff triage difficult.

- **Study notes**
  - This chunk is dominated by boundary vectors near min/max exponent ranges (`~±16380`, `~−16494`) and crafted cancellation pairs.
  - Compare behavior differences by format:
    - binary32/64 often saturate to infinities or max finite with overflow flags.
    - extended formats (`intel96`, `m68k96`, `binary128`) preserve more finite edge detail before rounding.
    - `ibm128` repeatedly carries xfail annotations, especially around rounding and errno semantics.
  - Useful parsing heuristic: treat each header `fma ...` block as one logical test vector, then inspect per-mode/per-format matrix for divergence.

### Chunk 23: `chunk-f5226a69f103-00023-of-00023`

### `sources/base-system/glibc/math/auto-libm-test-out-narrow-fma` (chunk `f5226a69f103-00023-of-00023`)

- **Purpose**
  - This chunk is expected-output data for glibc/libm `fma` narrow tests, focused on extreme-magnitude operands near format limits.
  - It encodes per-rounding-mode, per-target-format expected results and floating-point exception behavior.

- **Important symbols/configuration in this chunk**
  - Test op: `fma a b c`
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`
  - Target formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`
  - Case descriptors like `arg_fmt(1023,53,-1074,53)`, `arg_fmt(16383,64,-16445,64)`, `arg_fmt(16383,113,-16494,113)` identify exponent/significand regimes.
  - Status tags: `inexact`, `overflow`, `errno-erange`, `errno-erange-ok`, `missing-errno`, `xfail:ibm128-libgcc`, `xfail-rounding:ibm128-libgcc`.
  - Special outputs: `plus_infty`, `minus_infty`, and max-finite hex values.

- **Dependencies and assumptions**
  - Depends on glibc math test harness parsing this text format.
  - Depends on platform/compiler floating implementations, especially `libgcc` for `ibm128`.
  - Assumes IEEE-style exception/rounding semantics across multiple extended formats.

- **Integration role**
  - Acts as a golden baseline for automated regression checks in libm `fma`.
  - Records both strict expectations and known expected failures (`xfail`) so CI can separate regressions from accepted platform gaps.

- **Risks / watchpoints**
  - Heavy `xfail:ibm128-libgcc` coverage can hide new regressions in the same area.
  - Repeated `missing-errno` markers indicate errno-behavior fragility around overflow/edge cases.
  - Cross-format rounding differences (finite max vs infinity depending mode) are easy to misinterpret when updating generators/tests.

- **Study notes**
  - This tail chunk is dominated by overflow-boundary stress patterns with sign permutations of the same extremal triples.
  - `binary32`/`binary64` frequently toggle between max finite and infinity based on rounding mode; extended formats often stay finite longer.
  - `ibm128` is the main instability hotspot in this segment (xfails + rounding-specific expected divergence).
