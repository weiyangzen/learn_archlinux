# Research: sources/base-system/glibc/math/auto-libm-test-out-powr

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/auto-libm-test-out-powr`
Chunk count: 7

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-powr/chunk-ec5a84f8240e-00001-of-00007_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-powr/chunk-ec5a84f8240e-00002-of-00007_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-powr/chunk-ec5a84f8240e-00003-of-00007_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-powr/chunk-ec5a84f8240e-00004-of-00007_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-powr/chunk-ec5a84f8240e-00005-of-00007_research.md` |
| 6 | 1310720-1572864 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-powr/chunk-ec5a84f8240e-00006-of-00007_research.md` |
| 7 | 1572864-1650107 | `Docs/researches/chunks/sources/base-system/glibc/math/auto-libm-test-out-powr/chunk-ec5a84f8240e-00007-of-00007_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-ec5a84f8240e-00001-of-00007`

## CHUNK: `sources/base-system/glibc/math/auto-libm-test-out-powr` (bytes 0-262144)

### Purpose
This chunk is generated test-oracle data for `powr` in glibc math tests, not implementation code.  
It enumerates expected outputs across rounding modes and floating-point formats for many `powr(base, exponent)` inputs, including edge/extreme values.

### Important symbols/configuration in the data
- Test case headers: lines like `powr 10 0`, `powr 0.0 max`.
- Result records: `= powr <rounding> <format> <x> <y> : <expected> : <flags>`.
- Rounding modes covered: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats covered: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status/exception annotations:
  - `inexact-ok`
  - `overflow`, `underflow`
  - `errno-erange`, `errno-erange-ok`
  - expected failures such as `xfail:ibm128-libgcc` and `xfail-rounding:ibm128-libgcc`.

### Dependencies and integration role
- Depends on glibc’s libm test harness/parser understanding this exact textual schema.
- Integrates as a golden reference for cross-architecture and cross-rounding conformance checks.
- `xfail` tags encode platform/toolchain-specific known deviations (notably `ibm128-libgcc`), so CI/test logic can distinguish regressions from known issues.

### Key behaviors visible in this partial view
- Strong coverage of:
  - exponent `±0`, large magnitudes, `min_subnorm`, `max`
  - `±0` bases with many exponent representations
  - overflow/underflow boundaries and rounding-direction-dependent finite-vs-infinity outcomes
  - high-precision decimal/hex literal variants to stress parser/rounding edges.
- Shows architecture-dependent expected differences and tolerated errno behavior.

### Risks
- Very brittle golden file: tiny formatting/value drift can cause widespread failures.
- Extensive `xfail` usage can mask new regressions if not periodically audited.
- Cross-format explosion makes manual review difficult; high chance of unnoticed stale expectations.
- This is a partial chunk ending mid-record, so full-case grouping/completeness cannot be validated from this slice alone.

### Study notes
- Read per test case: header first, then compare all rounding/format rows for that input pair.
- Treat `xfail*` rows as technical debt markers; track trend by count/category.
- When investigating failures, classify first by `(format, rounding, exception flags)` before numeric delta.

### Chunk 2: `chunk-ec5a84f8240e-00002-of-00007`

## CHUNK Notes: `sources/base-system/glibc/math/auto-libm-test-out-powr` (chunk `ec5a84f8240e-00002-of-00007`)

### Purpose
This chunk is generated test-oracle data for `powr` in glibc/libm, not implementation code.  
It records expected outcomes across floating-point formats, rounding modes, and exception/errno behavior for many edge/near-boundary inputs.

### Important symbols / configuration visible
- Function under test: `powr`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Result/status tags:
  - `inexact-ok`
  - `underflow`, `overflow`
  - `errno-erange` / `errno-erange-ok`
  - `plus_infty`
  - `xfail:ibm128-libgcc` (known expected failures on that platform/toolchain combo).

### Dependencies and assumptions
- Depends on libm test harness behavior for:
  - per-rounding-mode execution (`fenv` control),
  - exception flag checks,
  - errno checks.
- Depends on architecture-specific floating formats and long-double implementations (notably `intel96`, `m68k96`, `ibm128`).
- Depends on external toolchain/runtime details for some xfails (`ibm128-libgcc`).

### Integration role
- Acts as a golden-output baseline consumed by automated math tests.
- Validates cross-platform numerical consistency and standards-adjacent behavior (rounding direction, exceptional conditions), including tolerated known divergences (`xfail`).

### Risks / fragility
- High brittleness to tiny numeric drift: one-ULP differences can flip expected hex literals.
- Platform/toolchain variance is significant (already visible via `xfail` cases).
- Rounding/errno coupling is easy to regress if test environment mishandles `fenv` or errno state.
- Large generated artifacts are difficult to review manually and can hide meaningful regressions in noise.

### Study notes
- This chunk heavily stresses:
  - bases extremely close to `1` (`0x1p+0`, `0x1.000000...p+0`, just below 1),
  - large positive/negative exponents,
  - transitions among normal/subnormal/zero/infinity.
- Pattern to understand quickly:
  - base `<1` with large positive exponent -> underflow toward 0,
  - base `<1` with large negative exponent -> overflow,
  - base `==1` -> `1` with `inexact-ok` in many cases.
- `xfail:ibm128-libgcc` entries are intentional known deviations, not immediate failures.

### Chunk 3: `chunk-ec5a84f8240e-00003-of-00007`

### `sources/base-system/glibc/math/auto-libm-test-out-powr` (chunk `00003/00007`)

**Purpose**
- This chunk is autogenerated expected-output data for `powr` libm tests in glibc.
- It records per-case expected numeric result plus FP-status expectations across rounding modes and floating formats.

**Important symbols / configuration visible in chunk**
- Record shape is effectively:  
  `= powr <rounding> <format> <x> <y> : <expected> : <expectations>`
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats/ABIs: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Expectation flags seen repeatedly:
  - `inexact-ok`
  - `underflow` / `overflow`
  - `errno-erange` and `errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failure path on that toolchain/format combo)
- Group headers like `powr <x> <y>` introduce clusters of nearby argument variants.

**Dependencies**
- Depends on IEEE-754 behavior, active rounding mode control, and platform long-double format behavior.
- Depends on libc/libgcc interactions for `ibm128` (explicitly acknowledged by `xfail:ibm128-libgcc`).
- Depends on test harness logic that compares both value and exception/errno behavior.

**Integration role**
- Serves as a baseline oracle for glibc `powr` regression tests.
- Encodes cross-architecture consistency expectations and deliberate per-arch divergences.
- Particularly targets boundary behavior near:
  - `x ≈ 1` (just below, exactly, just above),
  - very large magnitude exponents,
  - overflow/underflow thresholds and directed-rounding subnormal outcomes.

**Risks / fragility**
- High brittleness to tiny algorithmic or toolchain changes due to ulp-level expected literals.
- `xfail` entries can hide newly introduced real regressions if not periodically revalidated.
- `errno-erange` vs `errno-erange-ok` differences indicate policy-sensitive behavior that may drift across environments.
- Large repetitive datasets are hard to review manually; accidental generation drift is easy to miss.

**Study notes**
- Read this as a specification table, not source code.
- Pattern to track: same `(x,y)` across four rounding modes and multiple formats; only edge cases should differ.
- Good checkpoints when auditing:
  1. Transition points between finite result ↔ `0x0p+0` underflow ↔ `plus_infty` overflow.
  2. Smallest returned subnormal under `upward` (e.g., `0x4p-1076`, `0x8p-16448`, `0x4p-16496`).
  3. Consistency of `x=1` cases returning `1` independent of exponent sign/magnitude.

### Chunk 4: `chunk-ec5a84f8240e-00004-of-00007`

### CHUNK `chunk-ec5a84f8240e-00004-of-00007`  
**Source:** `sources/base-system/glibc/math/auto-libm-test-out-powr` (partial view)

- **Purpose**
  - This chunk is generated test output for `powr` in glibc `libm`, not implementation code.
  - It records expected/observed per-case outcomes across floating formats, rounding modes, and exception/`errno` behavior.

- **Important symbols / configuration visible**
  - Function under test: `powr`.
  - Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - FP formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
  - Status markers: `inexact-ok`, `underflow`, `overflow`, `errno-erange`, `plus_infty`, `0x0p+0`.
  - Expected-failure tag: `xfail:ibm128-libgcc`.

- **Dependencies / assumptions**
  - Depends on IEEE-754 semantics, rounding-mode control, floating exception flags, and `errno` handling.
  - Depends on platform-specific long-double/128-bit behavior (`intel96`, `m68k96`, `ibm128`) and libgcc behavior for IBM 128-bit paths.

- **Integration role**
  - Serves as a regression oracle for libm test harnesses: checks exact hexadecimal result + exception side effects per target format/mode.
  - Encodes architecture/toolchain quirks explicitly (notably `ibm128` xfails), allowing CI to distinguish known issues from regressions.

- **Observed risk areas**
  - High brittleness: exact hex expectations are sensitive to backend/toolchain changes.
  - `ibm128-libgcc` xfails can hide real regressions if not periodically revalidated.
  - Many near-boundary cases (max, min subnormal, huge exponents, near-1 bases) are precision-critical and prone to cross-platform drift.

- **Study notes**
  - Case blocks (`powr <x> <y>`) are followed by a full matrix of types/modes.
  - This chunk heavily stresses:
    - overflow/underflow thresholds (`10^±493x`, `1e27^±182`, `max`, `min_subnorm`)
    - directed-rounding differences at 1-ULP boundaries
    - tiny exponents around zero producing results near `1.0` with mode-dependent last-bit changes.
  - Repeated patterns suggest systematic boundary sweeps rather than ad-hoc examples.

### Chunk 5: `chunk-ec5a84f8240e-00005-of-00007`

## CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-powr` (chunk `ec5a84f8240e-00005-of-00007`)

- **Purpose:** This chunk is generated expected-output data for glibc/libm `powr` tests, not implementation code. It enumerates reference results for many input pairs, FP formats, and rounding modes.

- **What is being validated:**
  - `powr(x, y)` numeric result in hex-float form.
  - Behavior under all rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
  - Exception/status expectations: `inexact-ok`, `underflow`, `errno-erange`, `errno-erange-ok`.
  - Architecture/format-specific behavior across `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.

- **Important symbols/configuration observed:**
  - Test labels grouping scenarios (examples): `powr 1.01 min_subnorm`, `powr 1.01 -min_subnorm`, `powr 2 -100000.0`, `powr 2 -1022.125`, `powr 0.5 16383.875`.
  - Platform-specific expectation gating: `xfail:ibm128-libgcc` appears repeatedly for some `ibm128` underflow paths.
  - Extremal exponents are heavily exercised (`-1076`, `-16448`, `-16496`, around `-1024`, `-16384`) to stress subnormal/underflow boundaries.

- **Dependencies (inferred from content):**
  - glibc/libm `powr` implementation plus FP environment control (rounding-mode switching).
  - Per-format floating ABI support (`long double` variants and `ibm128`).
  - `errno`/exception reporting path, and libgcc interactions for some `ibm128` cases.

- **Integration role in repository:**
  - Acts as oracle output consumed by the libm test harness; regressions are detected by diffing actual results against this file.
  - Encodes cross-target portability expectations and known expected failures.

- **Risks / maintenance concerns:**
  - Extremely brittle to tiny numerical/rounding changes; even 1-ULP shifts will fail comparisons.
  - `ibm128` has known unstable/toolchain-sensitive areas (`xfail:ibm128-libgcc`), so baseline updates must be controlled.
  - Because this is an auto-generated artifact, manual edits are high risk and can desynchronize from generator logic.
  - Chunk is partial (starts/ends mid-stream), so full scenario coverage/context is outside this slice.

- **Study notes:**
  - Strong pattern: for tiny positive exponents, most modes return exactly `0x1p+0`, while `upward` often returns the next representable value above 1.
  - For tiny negative exponents, downward/towardzero often land just below 1, with tonearest/upward tending to `1`.
  - Major focus is transition behavior at underflow boundaries for powers of 2 and reciprocal powers (`2` with large negative exponents, `0.5` with large positive exponents).

### Chunk 6: `chunk-ec5a84f8240e-00006-of-00007`

## `sources/base-system/glibc/math/auto-libm-test-out-powr` (chunk `ec5a84f8240e-00006-of-00007`)

**Purpose**
- Generated oracle/output data for `powr` math tests in glibc `libm`.
- Encodes expected results for many input pairs, rounding modes, and FP formats.

**Important symbols/configuration seen in this chunk**
- Test case marker lines like `powr <x> <y>`.
- Result lines prefixed with `= powr <rounding> <format> ... : <expected> : <flags>`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- Formats: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status/expectation flags: `inexact-ok`, `underflow`, `errno-erange`, `errno-erange-ok`, and `xfail:ibm128-libgcc`.

**Dependencies and coupling**
- Depends on glibc/libm test harness conventions for parsing this text format.
- Tightly coupled to FP environment behavior (`fenv` rounding mode, underflow/errno handling) and architecture-specific long-double/128-bit implementations.

**Integration role**
- Acts as a cross-platform expected-results baseline for `powr`.
- Verifies numerics near sensitive regions: subnormal/underflow boundaries (`-972`, `-1024`, `-16384` scale), values near 1, and integer exponents (e.g., `10^-n`, near-1 powers).

**Risks / fragility**
- Very platform-sensitive; small backend/library differences can flip last-bit rounding or exception/errno expectations.
- `ibm128` entries include known expected failures (`xfail:ibm128-libgcc`), signaling non-uniform behavior across toolchains.
- Chunk is partial and ends mid-stream, so local interpretation must avoid assuming complete case blocks.

**Study notes**
- This segment is dominated by boundary-behavior validation, not generic correctness sampling.
- The file is data-only (no algorithm), but it reveals glibc’s contract surface for `powr`: exact bit patterns + FP exception semantics per type and rounding mode.

### Chunk 7: `chunk-ec5a84f8240e-00007-of-00007`

### CHUNK Notes — `sources/base-system/glibc/math/auto-libm-test-out-powr` (chunk `ec5a84f8240e-00007-of-00007`)

**Purpose**
- This chunk is generated test output for glibc `powr` math validation, not implementation code.
- It records expected/accepted outcomes across floating-point formats and rounding modes, including flags like `inexact`, `overflow`, `underflow`, and `errno-erange`.

**Important Symbols / Configuration Observed**
- Function under test: `powr`.
- Rounding modes: `downward`, `tonearest`, `towardzero`, `upward`.
- FP ABIs/types: `binary32`, `binary64`, `intel96`, `m68k96`, `binary128`, `ibm128`.
- Status annotations:
  - `inexact-ok`
  - `overflow errno-erange` / `overflow errno-erange-ok`
  - `underflow errno-erange` / `underflow errno-erange-ok`
  - `xfail:ibm128-libgcc` (known expected failure path for specific target/toolchain combos).
- Cases include:
  - near-1 bases with negative integer exponents (`-1` through `-7`) testing reciprocal sensitivity and directed rounding.
  - mixed fractional cases (`1.0625^1.125`, `1.5^1.03125`).
  - extreme magnitude cases triggering overflow/underflow boundaries.

**Dependencies / Context Signals**
- Depends on glibc libm test harness and architecture-specific long-double backends.
- Output format implies integration with automated expected-result comparison tooling.
- `xfail` tagging indicates coupling to platform/compiler runtime behavior (not purely algorithmic differences).

**Integration Role**
- Acts as a baseline oracle artifact for regression testing of `powr` across architectures and rounding semantics.
- Helps detect behavior drift in:
  - correctly rounded last-bit outcomes,
  - exception/errno signaling,
  - format-specific edge behavior.

**Risks / What to Watch**
- High fragility: tiny numeric/rounding changes can flip expected hex outputs.
- Cross-platform variance risk is explicit (`ibm128` xfail entries), so naïve “one-output-fits-all” checks can misclassify valid platform behavior.
- Because this is generated output, manual edits are risky and likely non-authoritative.

**Study Notes**
- Read this file as a conformance snapshot, not source logic.
- For debugging failures:
  1. Match failing tuple: `(rounding mode, FP format, input pair)`.
  2. Check whether case is marked `xfail`.
  3. Separate numeric mismatch from exception/errno mismatch.
- This final chunk heavily emphasizes extreme/exponentially sensitive cases; pair with earlier chunks for domain/NaN/special-value coverage.
