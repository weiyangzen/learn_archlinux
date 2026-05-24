# Research: sources/base-system/glibc/math/libm-test-ufromfpx.inc

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/libm-test-ufromfpx.inc`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-ufromfpx.inc/chunk-65eb87e88075-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-ufromfpx.inc/chunk-65eb87e88075-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-ufromfpx.inc/chunk-65eb87e88075-00003-of-00004_research.md` |
| 4 | 786432-876727 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-ufromfpx.inc/chunk-65eb87e88075-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-65eb87e88075-00001-of-00004`

## CHUNK: `sources/base-system/glibc/math/libm-test-ufromfpx.inc` (partial, bytes 0–262144)

### Purpose
This chunk defines a large table-driven test dataset for `ufromfpx` behavior in glibc `libm` tests, focused on float-to-unsigned-integer conversion under explicit rounding and bit-width constraints, including exception/`errno` expectations.

### Important symbols and configuration
- `#include "libm-test-driver.c"`: pulls in the test harness/macros.
- `static const struct test_fiu_f_data ufromfpx_test_data[]`: primary test vector array in this chunk.
- Core macro pattern:
  - `TEST_fiu_f(func, input, rounding_mode, width, expected, expected_flags)`
- Rounding mode constants used:
  - `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`
- Width parameter behavior is explicitly documented:
  - Large `width` values are treated as return-type width.
- Expected status/exception flags used heavily:
  - `NO_INEXACT_EXCEPTION`, `INEXACT_EXCEPTION`, `INVALID_EXCEPTION`
  - `ERRNO_EDOM`, `ERRNO_UNCHANGED`
- Compile-time coverage expansion:
  - `#if MANT_DIG >= 53`
  - `#if MANT_DIG >= 64`
- Boundary/value constants heavily exercised:
  - `plus_infty`, `minus_infty`, `qnan_value`, `snan_value`
  - `plus_zero`, `minus_zero`
  - `min_subnorm_value`, `min_value`, `max_value`, `MAX_EXP`, `UINT_MAX`
  - Extensive power-of-two and hex edge literals.

### Dependencies
- Depends on libm test harness definitions from `libm-test-driver.c`:
  - struct types (`test_fiu_f_data`)
  - macros (`TEST_fiu_f`)
  - symbolic constants and exception flag machinery.
- Depends on platform/type configuration (`MANT_DIG`, integer width assumptions).

### Integration role
- This `.inc` file is a data payload used by glibc’s math test framework (likely included by a driver that iterates `ufromfpx_test_data`).
- It encodes conformance expectations for:
  - domain errors (`errno = EDOM`) on invalid unsigned conversions,
  - inexact signaling on fractional-to-integer conversions,
  - rounding-mode-specific outcomes,
  - width-limited representability rules.

### Risks / notable findings
- Very large hand-maintained table: high risk of copy/paste drift.
- One suspicious function-name mismatch appears in this chunk:
  - `TEST_fiu_f (fromfpx, -0x1.000002p63, ...)` inside a `ufromfpx` dataset section; could be intentional reuse or a typo requiring verification in surrounding chunks/files.
- Behavior around signed zero (`minus_zero`) is explicitly tested and subtle; backend/runtime differences can cause fragile failures.
- Conditional blocks (`MANT_DIG`) mean coverage differs by FP format; some edge cases may be untested on narrower mantissas.
- This chunk ends mid-entry, so full table completeness and execution wiring are not visible yet.

### Study notes
- Confirm macro and struct semantics in `libm-test-driver.c` (argument ordering, expected-result type handling).
- Verify whether mixed `fromfpx` entries in this file are intentional.
- Track how this `.inc` is included and executed (to confirm which FP types/ABIs instantiate it).
- Compare generated section (“generated with `gen-fromfp-tests.py`”) against script output rules for maintainability.

### Chunk 2: `chunk-65eb87e88075-00002-of-00004`

### `sources/base-system/glibc/math/libm-test-ufromfpx.inc` (chunk `65eb87e88075-00002-of-00004`)

**Purpose**
- This chunk is a dense conformance matrix for `ufromfpx`, focused on non-integer and boundary-adjacent inputs.
- It validates unsigned conversion behavior across rounding modes, width/precision limits, and IEEE/errno side effects.

**Important symbols and configuration**
- `TEST_fiu_f(...)`: primary test macro driving each case (function, input literal, rounding mode, width-like argument, expected result, expected exception/errno flags).
- Rounding mode constants: `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
- Expected sentinels: `qnan_value` (invalid-domain result marker), `minus_zero` (signed-zero preservation checks), integer literals (`0`, `1`, `2`, ...).
- Status flags: `INEXACT_EXCEPTION`, `NO_INEXACT_EXCEPTION`, `INVALID_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`.
- Feature gates: many `#if MANT_DIG >= {53,64,106,113}` blocks to scale cases by floating format precision.

**Dependencies**
- Depends on glibc libm test harness macros/types/constants (not shown in this chunk), including exception/errno check plumbing.
- Depends on floating-point environment behavior and exact binary literal parsing (`0x...p...` forms).
- Depends on platform `MANT_DIG` configuration and likely per-type test instantiation machinery from surrounding include context.

**Integration role**
- Acts as generated/templated test data included by broader libm test drivers.
- Provides cross-architecture regression coverage for `ufromfpx` correctness near half-way ties and ULP-neighbor values, where rounding-rule bugs are common.
- Encodes observable contract: return value + floating exceptions + errno for each mode and representability constraint.

**Risks / fragility**
- High duplication volume increases maintenance risk (easy to introduce inconsistent expected flags across near-identical rows).
- Subtle platform differences in exception signaling or signed-zero handling can cause noisy failures.
- Conditional `MANT_DIG` partitions can hide gaps if a target precision path is rarely exercised.
- Because this is a partial chunk, surrounding macro definitions and generation logic may further constrain interpretation.

**Study notes**
- The data pattern shows systematic sweeps:
  - around `0.5`, `0.75`, `0.9`, then larger fractional values (`1.25`...),
  - plus “`N ± 1 ulp`” hex cases for tie-boundary stress,
  - repeated for positive and negative inputs.
- Negative non-integers for unsigned conversion frequently expect invalid-domain (`qnan_value` + `ERRNO_EDOM`) except specific rounding-to-`-0` paths, which are explicitly checked with `minus_zero`.
- Read this chunk as a truth table for policy, not algorithm; implementation logic likely lives elsewhere, while this file enforces externally visible behavior.

### Chunk 3: `chunk-65eb87e88075-00003-of-00004`

## `sources/base-system/glibc/math/libm-test-ufromfpx.inc` (chunk `65eb87e88075-00003-of-00004`)

### Purpose
This chunk is a large table of **conformance test vectors** for `ufromfpx`, focused on float-to-unsigned-integer conversion behavior at rounding boundaries. It validates returned value, floating-point exceptions, and `errno` for many edge-case inputs.

### Important symbols/configuration
- `TEST_fiu_f(...)`: per-case test macro (function under test + input + rounding mode + width/precision argument + expected result + expected flags).
- `ufromfpx`: target function being validated.
- Rounding mode constants:
  - `FP_INT_UPWARD`
  - `FP_INT_DOWNWARD`
  - `FP_INT_TOWARDZERO`
  - `FP_INT_TONEARESTFROMZERO`
  - `FP_INT_TONEAREST`
- Expected-result sentinels/flags:
  - `qnan_value` for invalid-domain outcomes
  - `INEXACT_EXCEPTION`, `NO_INEXACT_EXCEPTION`, `INVALID_EXCEPTION`
  - `ERRNO_EDOM`, `ERRNO_UNCHANGED`
- Compile-time gating:
  - `#if MANT_DIG >= 53`, `>= 64`, `>= 106`, `>= 113`
  - selects precision-specific vectors (double, extended, quad-like mantissa widths).
- Boundary constants:
  - many hex-float values around `.7ffff...` / `.8` and around integer transitions.
  - integer limits include `UINT_MAX` and explicit `...LL` expected results.

### Dependencies
- Relies on the libm test harness macros and exception/errno checking framework defined elsewhere.
- Depends on C floating environment/TS-style rounding mode constants and platform `MANT_DIG`.
- Uses `UINT_MAX`, integer literal widths, and NaN test constants from shared test infrastructure.

### Integration role
This data drives automated libm regression tests to ensure `ufromfpx` is:
- rounding-mode correct,
- precision-parameter aware,
- IEEE-exception/`errno` conformant,
across multiple floating formats and boundary points.

### Risks / maintenance concerns
- Very high volume and repetitive structure: easy to introduce copy/paste mistakes.
- Behavior is precision-gated (`MANT_DIG`), so platform coverage differs and bugs can hide behind `#if`.
- Exception/`errno` expectations may be sensitive to libc/fenv implementation details.
- Chunk is partial (ends mid-sequence), so local reasoning must avoid assuming section closure/order beyond visible data.

### Study notes
- Strong pattern: small precision/bit-width arguments often produce invalid (`qnan_value`, `ERRNO_EDOM`), then become valid once threshold is crossed.
- Boundary cases around exact half/fraction transitions (`...7ffff...`, `...8`, `...800000...`) distinguish `TONEAREST` vs `TONEARESTFROMZERO` and directed modes.
- Repeated case families at larger magnitudes (`0x200000...`, `0x80000000...`, `0x100000000...`) show scaling of the same rounding/exception rules.

### Chunk 4: `chunk-65eb87e88075-00004-of-00004`

## `sources/base-system/glibc/math/libm-test-ufromfpx.inc` (chunk `00004/00004`)

### Purpose
This tail chunk finalizes `ufromfpx` conformance tests, focusing on edge/overflow boundaries where result validity depends on:
- integer rounding direction (`FP_INT_*`)
- integer-width parameter (e.g., `31/32/64/65/...`, `UINT_MAX`)
- floating format capabilities (`MANT_DIG`, `MAX_EXP`)

It heavily checks exception/errno behavior (`INEXACT`, `INVALID`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`) in addition to numeric output.

### Important symbols and configuration
- `TEST_fiu_f(...)`: core test-case macro used throughout this chunk.
- `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`: tested rounding policies.
- `MANT_DIG` gates (`>=64`, `>=72`, `>=80`): enables precision-specific boundary vectors.
- `MAX_EXP` gates (`>=1024`, `>=16384`): enables very-large-exponent vectors.
- `qnan_value`: expected return for invalid/out-of-range cases.
- `ALL_RM_TEST(ufromfpx, ...)` + `RUN_TEST_LOOP_fiu_f`: executes the full test table.
- `do_test()` only calls `ufromfpx_test()`, making this file a dedicated single-suite unit.

### Dependencies
Relies on glibc libm-test harness macros/types/constants (not defined in this chunk), including:
- test-loop and registration macros
- floating exception/errno expectation flags
- floating-literal parsing in hex (`0x...p...`) across target formats

### Integration role
This chunk is the execution endpoint of the file:
- closes/uses `ufromfpx_test_data`
- defines `ufromfpx_test()`
- exposes `do_test()` entry used by the surrounding test runner infrastructure

### Risks / fragility points
- Precision-conditional expectations can diverge across architectures if `MANT_DIG`/`MAX_EXP` assumptions drift.
- Boundary values around `2^N` and halfway fractions (`...7f`, `...8`, `...81`) are sensitive to rounding-rule interpretation.
- Comments indicate split semantics (“compat functions” vs C23-acceptable ranges); mixing build modes could cause false failures.
- Extensive hardcoded expected errno/exception behavior may be brittle if platform fenv handling differs.

### Study notes
- This chunk is primarily about *range+rounding+status-flag correctness*, not generic numeric conversion.
- A practical reading strategy: group cases by threshold families (`2^31`, `2^63`, `2^64`, `2^127`, `2^1023`, `2^16383`, and extended-precision 71/72-bit boundaries), then compare expected behavior across the five `FP_INT_*` modes.
- Since this is chunk 4/4, earlier chunks likely define the full dataset declaration and related helper macros; verify there for complete context.
