# Research: sources/base-system/glibc/math/libm-test-fromfp.inc

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/libm-test-fromfp.inc`
Chunk count: 6

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-fromfp.inc/chunk-05307b363be5-00001-of-00006_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-fromfp.inc/chunk-05307b363be5-00002-of-00006_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-fromfp.inc/chunk-05307b363be5-00003-of-00006_research.md` |
| 4 | 786432-1048576 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-fromfp.inc/chunk-05307b363be5-00004-of-00006_research.md` |
| 5 | 1048576-1310720 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-fromfp.inc/chunk-05307b363be5-00005-of-00006_research.md` |
| 6 | 1310720-1547826 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-fromfp.inc/chunk-05307b363be5-00006-of-00006_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-05307b363be5-00001-of-00006`

## `sources/base-system/glibc/math/libm-test-fromfp.inc` (chunk `00001/00006`)

### Purpose
This chunk is the front section of a large generated/curated test table for `fromfp` behavior in glibc’s libm tests. It validates rounding-to-integer semantics under explicit rounding modes and bit-width constraints, including domain/exception handling.

### Important symbols and configuration
- `#include "libm-test-driver.c"`: pulls in the generic libm test harness/macros.
- `static const struct test_fiu_f_data fromfp_test_data[]`: main test vector table.
- `TEST_fiu_f(...)`: per-case descriptor; arguments encode function name, input FP value, rounding mode, `width`, expected result, and expected exception/errno flags.
- Rounding modes exercised heavily:
  - `FP_INT_UPWARD`
  - `FP_INT_DOWNWARD`
  - `FP_INT_TOWARDZERO`
  - `FP_INT_TONEARESTFROMZERO`
  - `FP_INT_TONEAREST`
- Error/flag expectations encoded with bitwise flags such as:
  - `INVALID_EXCEPTION`
  - `NO_INEXACT_EXCEPTION`
  - `ERRNO_EDOM`
  - `ERRNO_UNCHANGED`
- Compile-time gating for precision-specific cases:
  - `#if MANT_DIG >= 53`
  - `#if MANT_DIG >= 64`

### Dependencies
- Depends on libm test infrastructure (`libm-test-driver.c`) and macro/type definitions (`TEST_fiu_f`, `test_fiu_f_data`, constants like `qnan_value`, `plus_infty`, `MAX_EXP`, `UINT_MAX`, `MANT_DIG`).
- Depends on IEEE-754 environment/exception model used by glibc tests.

### Integration role
- Acts as a data-driven oracle for the `fromfp` test runner (later in file / harness code).
- Encodes portability-sensitive expectations across FP formats and mantissa sizes.
- Covers both manually curated edge classes and script-generated bulk cases (`gen-fromfp-tests.py` comment appears in this chunk).

### Risks and fragility
- Very large generated tables are hard to review manually; accidental edits are high-risk.
- Behavior near precision/width boundaries is architecture- and format-sensitive; incorrect `MANT_DIG` gating can cause false failures.
- Exception/errno expectations are strict and can be sensitive to runtime FP environment differences.
- This chunk ends mid-table (partial view), so full coverage logic and runner wiring are not visible yet.

### Study notes
- Early block emphasizes invalid-domain classes: infinities, NaNs (quiet/signaling), extreme magnitudes, and width `0`.
- Zero/sign-zero behavior is explicitly tested, including preservation of `-0`.
- Generated section systematically sweeps integer-like values across widths around power-of-two boundaries (`0x3fffff`, `0x400000`, `0x800000`, `...`) to catch off-by-one width logic.
- A useful follow-up when reading later chunks: map one `TEST_fiu_f` row to the runner macro expansion in `libm-test-driver.c` to confirm exact call/compare semantics.

### Chunk 2: `chunk-05307b363be5-00002-of-00006`

### CHUNK: `sources/base-system/glibc/math/libm-test-fromfp.inc` (chunk-05307b363be5-00002-of-00006)

- **Purpose**
  - This chunk is a large, table-driven test matrix for `fromfp`, validating float-to-integer conversion behavior across rounding modes, magnitude limits, sign handling, and precision-dependent boundaries.
  - It focuses heavily on boundary values (powers of two, near-`INT64`/`UINT64` edges, and fractions around `0.5`, `1.0`, `2.0`).

- **Important symbols / configuration**
  - `TEST_fiu_f(...)`: primary test macro used to define each case.
  - Rounding mode inputs: `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
  - Precision/portability gates: `#if MANT_DIG >= 53/64/106/113`.
  - Expected-result helpers/constants: `qnan_value`, `minus_zero`, `min_subnorm_value`, `min_value`, `INT64_MAX`, `UINT_MAX`.
  - Expected status flags: combinations of `NO_INEXACT_EXCEPTION`, `INVALID_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`.

- **Dependencies**
  - Depends on libm test harness macros/types and FP environment expectation flags defined elsewhere in the same test framework.
  - Depends on target floating type mantissa width (`MANT_DIG`) to include/exclude higher-precision edge cases.

- **Integration role**
  - Serves as conformance/regression coverage for `fromfp` semantics in glibc math tests.
  - Encodes expected behavior for both common and architecture-specific FP formats, helping prevent regressions in rounding, domain checks, and signed-zero behavior.

- **Key behavioral patterns visible in this chunk**
  - For too-small integer-width parameter values, expected result is `qnan_value` with `INVALID_EXCEPTION|ERRNO_EDOM`.
  - Around `|x| < 1`, results differ by rounding mode and sign; negative tiny values often preserve `-0` for upward/toward-zero/nearest.
  - Tie and near-tie cases (`0.5`, `0.499`, `0.501`, hex literals near half/one) distinguish `TONEAREST` vs `TONEARESTFROMZERO`.
  - Large exact integers at bit boundaries are accepted only when width parameter is large enough; otherwise domain failure is expected.

- **Risks / maintenance concerns**
  - Very high duplication makes manual review/error detection difficult (copy/paste risk in expected values/flags).
  - Conditional `MANT_DIG` branches can hide platform-specific gaps until tested on matching hardware/ABI.
  - Since this is a partial chunk, local consistency appears strong, but correctness of surrounding grouping/order must be verified in adjacent chunks.

- **Study notes**
  - Read this as a generated/structured matrix: fixed input value + all rounding modes + varying width parameter.
  - Pay special attention to transition points: `(n-1, n, n+1)` width thresholds and fractional boundaries near `.5`.
  - Signed-zero expectations (`minus_zero`) are a major semantic check, not incidental formatting.

### Chunk 3: `chunk-05307b363be5-00003-of-00006`

### `sources/base-system/glibc/math/libm-test-fromfp.inc` (chunk `05307b363be5-00003-of-00006`)

- **Purpose:** This chunk is a large conformance matrix for `fromfp` behavior, validating how floating-point inputs convert to integer results across rounding modes, width constraints, and exception/`errno` outcomes.
- **Important symbols/configuration:** Repeated `TEST_fiu_f(fromfp, input, FP_INT_*, width, expected, flags)` cases; rounding selectors `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`; expected-failure sentinel `qnan_value`; status flags like `INVALID_EXCEPTION`, `NO_INEXACT_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`; compile-time precision gates `#if MANT_DIG >= 53` and `#if MANT_DIG >= 64`.
- **Observed test structure:** 
  - Decimal and hex-float inputs (including ±2.25, ±2.5, ±3.5, etc.) cover tie and non-tie rounding behavior.
  - “Near-boundary” literals (e.g., `0x1.000002p0`, `0x2.fffffcp-1`, higher-precision variants under `MANT_DIG` guards) target ±1 ULP sensitivity.
  - Small `width` values frequently produce invalid-domain expectations (`qnan_value` + `ERRNO_EDOM`), while larger widths (e.g., `64`, `UINT_MAX`) expect stable integer outputs.
- **Dependencies:** Relies on the glibc/libm test harness macros and exception-check framework, IEEE-754 rounding/exception semantics, and platform float-format characteristics (`MANT_DIG`).
- **Integration role:** Acts as generated/curated data for repository-wide libm correctness checks; this file feeds automated math test runs that guard `fromfp` semantics across architectures and precisions.
- **Risks:** Very high-volume table data is hard to audit manually; easy to introduce copy/paste inconsistencies; behavior is tightly coupled to FP environment and target precision, so portability/regression risk is concentrated around rounding ties, ULP-edge literals, and exception signaling.
- **Study notes:** 
  - Width handling is as important as rounding mode in these tests.
  - `TONEAREST` vs `TONEARESTFROMZERO` differences are explicitly exercised at half-way cases and sign-flipped inputs.
  - This chunk is partial (starts/ends mid-block), so macro definitions and surrounding grouping logic must be read in adjacent chunks for full context.

### Chunk 4: `chunk-05307b363be5-00004-of-00006`

### CHUNK `chunk-05307b363be5-00004-of-00006` — `sources/base-system/glibc/math/libm-test-fromfp.inc`

**Purpose (in this chunk)**
- This segment is a dense table of conformance vectors for `fromfp`, focused on conversion/rounding behavior around fractional boundaries and integer cutoffs.
- It stress-tests many near-boundary hex floating literals (both signs) against all rounding-direction enums and multiple “width/range” parameters.

**Important symbols / configuration**
- `TEST_fiu_f(fromfp, <x>, <round_mode>, <arg>, <expected>, <flags>)` is the core test macro pattern here.
- Rounding modes exercised repeatedly:
  - `FP_INT_UPWARD`
  - `FP_INT_DOWNWARD`
  - `FP_INT_TOWARDZERO`
  - `FP_INT_TONEARESTFROMZERO`
  - `FP_INT_TONEAREST`
- Expected-status flags are central to correctness checks:
  - `NO_INEXACT_EXCEPTION`
  - `INVALID_EXCEPTION`
  - `ERRNO_EDOM`
  - `ERRNO_UNCHANGED`
- Invalid-domain expectation sentinel appears as `qnan_value`.
- Precision-gated blocks appear in this slice:
  - `#if MANT_DIG >= 106`
  - `#if MANT_DIG >= 113`
  These add higher-precision edge literals.

**Dependencies**
- Depends on libm-test harness macros/constants (`TEST_fiu_f`, exception/errno flag constants, `qnan_value`).
- Depends on C floating-point environment semantics (FP exceptions + errno behavior).
- Depends on target floating format via `MANT_DIG` feature gating.

**Integration role**
- Acts as generated/curated oracle data for libc math regression tests, not implementation logic.
- Verifies that `fromfp` behavior is stable across architectures/ABIs and precision variants, especially at representability boundaries.

**Observed behavioral themes in this chunk**
- Systematic sign symmetry: positive and negative cases are mirrored.
- Boundary-driven invalidity: small `<arg>` values frequently force `INVALID_EXCEPTION|ERRNO_EDOM`.
- When conversion is representable, results align with rounding mode and keep `ERRNO_UNCHANGED`.
- Tests are heavily concentrated on values infinitesimally above/below integers (`...0002p`, `...fffc`, etc.) to catch off-by-one rounding errors.

**Risks / maintenance concerns**
- Extremely repetitive data is high-risk for copy/paste or generation mistakes.
- A single wrong expected integer/flag in this region can cause platform-specific false failures that are hard to diagnose.
- Precision-gated sections (`MANT_DIG >= 106/113`) can silently diverge from lower-precision expectations if not regenerated carefully.

**Study notes**
- Treat this as declarative spec coverage; understanding macro definitions elsewhere is required to interpret each field precisely.
- Best reading strategy: compare one literal across all rounding modes and width args, then verify sign-mirrored block.
- For future audits, prioritize transitions where expectations switch between `qnan_value + EDOM` and concrete integers.

### Chunk 5: `chunk-05307b363be5-00005-of-00006`

### `sources/base-system/glibc/math/libm-test-fromfp.inc` (chunk `05307b363be5-00005-of-00006`)

**Purpose**
- This chunk is a dense table of conformance test vectors for `fromfp`, focused on rounding behavior, domain checking, and exception/`errno` signaling at precision boundaries.

**Important symbols / configuration**
- `TEST_fiu_f(...)`: test-case macro (function name + input + rounding mode + width-like parameter + expected result + expected flags).
- Rounding mode constants: `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
- Expected special values/flags: `qnan_value`, `NO_INEXACT_EXCEPTION`, `INVALID_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`.
- Compile-time gates:
  - `#if MANT_DIG >= 53` section heavily exercised here.
  - Transition into `#if MANT_DIG >= 64` near the end of the chunk.
- Width parameter sweeps include small values (`0`, `1`, `20`…`35`) and large sentinel (`UINT_MAX`).

**Dependencies**
- Depends on surrounding libm test harness macros/types and floating exception machinery.
- Depends on definitions of `MANT_DIG`, NaN sentinel values, and flag bitmasks.
- Uses hex floating literals to encode exact representable edge values.

**Integration role**
- Acts as data-driven validation included by broader glibc math tests.
- Verifies that `fromfp` obeys specified rounding mode semantics and reports invalid/domain errors when requested integer width cannot represent the result.
- Covers positive/negative symmetry and “just below / tie / just above” thresholds around integer boundaries.

**Risks / fragility**
- Very high maintenance burden: huge repetitive matrix, easy to introduce copy/paste expectation errors.
- Boundary-heavy expectations are sensitive to precision gates (`MANT_DIG`) and can diverge across formats/targets if macros or assumptions drift.
- Because this is only a chunk, continuity/context (macro expansion details, section starts/ends) must be checked before modifying.

**Study notes**
- Pattern to track: for insufficient width, expected output is `qnan_value` with `INVALID_EXCEPTION | ERRNO_EDOM`; otherwise integer result with `ERRNO_UNCHANGED`.
- Key value families in this chunk:
  - near `.7ffff...`, `.8`, `.800000...` (tie/neighborhood probes),
  - escalating magnitudes (`0x100000...`, `0x80000000...`, `0x1ffffffff...`) aligned to 31–35+ bit boundaries.
- Next pass should confirm `FP_INT_TONEAREST` vs `FP_INT_TONEARESTFROMZERO` tie behavior consistency at every sign/magnitude boundary.

### Chunk 6: `chunk-05307b363be5-00006-of-00006`

## `sources/base-system/glibc/math/libm-test-fromfp.inc` (chunk `...00006-of-00006`)

### Purpose
This tail chunk finalizes `fromfp` conformance tests, focusing on boundary/overflow behavior for large magnitudes, sign handling, and rounding-mode-dependent outcomes. It closes by wiring the dataset into the test runner (`fromfp_test` → `do_test`).

### Important symbols and configuration
- `TEST_fiu_f(...)`: core test-case macro used throughout this chunk.
- Rounding selectors: `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
- Expected status flags: `NO_INEXACT_EXCEPTION`, `INVALID_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`.
- Sentinel/expected values: `qnan_value`, integer boundary literals (`0x8000...`, `INT64_MAX`, `-INT64_MAX-1`, `0x1p64`, `0x1p127`, `0x1p1023`, `0x1p16383`, etc.).
- Compile-time gates: `#if MANT_DIG >= 64/72/80`, `#if MAX_EXP >= 1024/16384` to enable format-specific high-range cases.
- Harness glue at end:
  - `fromfp_test_data` (array closed in this chunk),
  - `fromfp_test()` using `ALL_RM_TEST(... RUN_TEST_LOOP_fiu_f ...)`,
  - `do_test()` entry point.

### Dependencies
- Depends on libm/glibc test harness macros and loop drivers (`ALL_RM_TEST`, `RUN_TEST_LOOP_fiu_f`).
- Depends on floating format traits (`MANT_DIG`, `MAX_EXP`) and FP exception/errno framework.
- Depends on C23 `fromfp` semantics (notably width/overflow behavior and rounding-mode interaction).

### Integration role
This is the exhaustive edge-case tail of the `fromfp` test suite: it validates that `fromfp` returns either valid integral results or invalid-domain signaling exactly as specified across architectures/FP formats, then exposes the test through `do_test()` for the global math test driver.

### Risks / fragility
- Very high literal/matrix density increases maintenance risk (easy to introduce copy/paste expectation mistakes).
- Coverage is compile-time gated; some targets skip major blocks (`MANT_DIG`, `MAX_EXP`), potentially hiding format-specific regressions.
- Behavior is tightly coupled to exact rounding and exception semantics; platform/toolchain FP differences can cause subtle failures.
- “Compat vs C23” comment indicates intentional behavior split; regression risk exists if wrappers/ABI variants are mixed.

### Study notes
- Width-threshold pattern is central: many cases pivot exactly at `N`, `N+1` bit-style boundaries.
- Rounding-mode-dependent overflow is explicitly stressed (same input flips between valid/invalid depending on mode).
- Large signed/unsigned edge vectors are systematically mirrored (`+/-`, near half-ULP-like literals `.7f`, `.8`, `.81`).
- End-of-file confirms this chunk is both the largest boundary matrix and the runner hookup, so it is the key place to audit expected-value correctness.
