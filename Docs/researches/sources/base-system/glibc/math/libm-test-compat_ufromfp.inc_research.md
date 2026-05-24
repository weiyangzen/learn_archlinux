# Research: sources/base-system/glibc/math/libm-test-compat_ufromfp.inc

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/base-system/glibc/math/libm-test-compat_ufromfp.inc`
Chunk count: 4

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-compat_ufromfp.inc/chunk-8b923b55b7fe-00001-of-00004_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-compat_ufromfp.inc/chunk-8b923b55b7fe-00002-of-00004_research.md` |
| 3 | 524288-786432 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-compat_ufromfp.inc/chunk-8b923b55b7fe-00003-of-00004_research.md` |
| 4 | 786432-806569 | `Docs/researches/chunks/sources/base-system/glibc/math/libm-test-compat_ufromfp.inc/chunk-8b923b55b7fe-00004-of-00004_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-8b923b55b7fe-00001-of-00004`

### `sources/base-system/glibc/math/libm-test-compat_ufromfp.inc` (chunk 1/4)

- **Purpose**
  - Defines compatibility test vectors for pre-C23 `ufromfp` in glibc `libm`, focusing on conversion-to-`uintmax_t` behavior across rounding modes, width constraints, exceptions, and `errno`.

- **Important symbols/configuration**
  - `COMPAT_VER` is built from `FIRST_VERSION_libm_` + `FUNC_TEST(ufromfp)` using token-concat macros.
  - Test block is gated by `#if TEST_COMPAT(libm, COMPAT_VER, GLIBC_2_43)`, so it only runs when that compatibility symbol path is relevant.
  - Declares and binds compat entrypoint:
    - `uintmax_t FUNC_TEST(compat_ufromfp)(FLOAT, int, unsigned int);`
    - `compat_symbol_reference(... FUNC_TEST(ufromfp), COMPAT_VER);`
  - Main dataset: `static const struct test_fiu_U_data compat_ufromfp_test_data[]`.
  - Uses all integer-rounding modes: `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
  - Width stress values repeatedly include `0`, small widths, `64`, and `UINT_MAX`.
  - Precision-dependent cases are gated by `#if MANT_DIG >= 53`, `>= 64`, `>= 106`.

- **Dependencies**
  - `<shlib-compat.h>` and `<first-versions.h>` for symbol-version compatibility plumbing.
  - `"libm-test-driver.c"` for test infrastructure (`TEST_fiu_U`, expectation flags, data structs, `FUNC_TEST`/`FLOAT` test parametrization).

- **Integration role**
  - Acts as a large conformance matrix feeding the libm test harness for legacy symbol behavior, ensuring old symbol versions still match documented error/rounding semantics.
  - Mixes hand-written corner cases and generated coverage (`gen-fromfp-tests.py` marker appears in this chunk).

- **Behavior covered in this chunk**
  - Invalid-domain coverage: infinities, NaNs (qNaN/sNaN and signed variants), large out-of-range magnitudes, negative values for unsigned conversion, and width `0` (expected `INVALID_EXCEPTION|ERRNO_EDOM`).
  - Valid zero behavior: `±0` accepted for nonzero widths with unchanged `errno`.
  - Extensive boundary checks around bit-width thresholds and exact integers (`0x3fffff`, `0x400000`, `...`, up through 64-bit boundaries).
  - Fractional inputs near 0 and 1 (including subnormals and precision-specific edge literals) to validate rounding-mode-dependent outcomes.

- **Risks / review hotspots**
  - Very large generated table is brittle and hard to manually audit; accidental drift between generator logic and expected flags is easy.
  - Behavior depends on target floating precision (`MANT_DIG`); some architectures may miss important edge coverage if guards exclude blocks.
  - Heavy dependence on harness macros means subtle macro changes can silently alter many expectations.
  - This chunk ends mid-entry (`0x0.fffffffff...`), so registration/execution glue and later-case balance are not visible yet.

- **Study notes**
  - Use this file to infer glibc’s compatibility contract for `ufromfp`: domain errors, width semantics, and rounding guarantees are encoded directly in expected flags/results.
  - Next chunk(s) should be checked for:
    - how `compat_ufromfp_test_data` is consumed/registered,
    - closing coverage for remaining fractional/tie cases,
    - any per-type overrides or harness hooks not visible here.

### Chunk 2: `chunk-8b923b55b7fe-00002-of-00004`

### `sources/base-system/glibc/math/libm-test-compat_ufromfp.inc` (chunk `8b923b55b7fe-00002-of-00004`)

- **Purpose**
  - This chunk is a dense conformance/regression matrix for `ufromfp` (floating → unsigned integer conversion with explicit rounding mode and width constraints).
  - It stress-tests behavior around fractional boundaries (`0.5`, `1.5`, `2.5`, etc.), near-integer hex-float values, and `±1ulp` neighborhoods.

- **Important symbols/configuration**
  - `TEST_fiu_U(...)`: test harness macro for unsigned conversion cases (input, rounding mode, integer-width parameter, expected result, expected exception/errno flags).
  - `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`: explicit rounding semantics under test.
  - `MANT_DIG` feature gates (`>=53`, `>=64`, `>=106`, `>=113`): precision-tiered cases for different floating formats.
  - `UINT_MAX` in width slot: exercises extreme width argument.
  - Expected status flags repeatedly combine:
    - `NO_INEXACT_EXCEPTION`
    - `INVALID_EXCEPTION`
    - `ERRNO_EDOM`
    - `ERRNO_UNCHANGED`
    - `IGNORE` for result when error path is expected.

- **Dependencies**
  - Depends on libm/glibc math test infrastructure macros and exception/errno verification plumbing.
  - Depends on floating-format compile-time properties (`MANT_DIG`) and platform fenv behavior.

- **Integration role**
  - Acts as compatibility validation for `ufromfp` semantics across architectures/precisions.
  - Encodes expected rounding and domain-error behavior for both positive and negative non-integer inputs under width constraints.
  - Helps prevent silent regressions in conversion edge cases that are easy to break in low-level math/runtime changes.

- **Risks / fragility**
  - Very large hand-enumerated matrix is hard to audit; accidental copy/paste expectation drift is plausible.
  - Behavior relies on subtle spec interpretation (invalid vs representable, errno + FP exception coupling).
  - Platform/compiler differences in floating exception handling could cause non-portable failures.
  - Conditional `MANT_DIG` coverage means some precision-specific bugs may be invisible on narrower builds.

- **Study notes**
  - Read this chunk as a Cartesian-product pattern: **input boundary** × **rounding mode** × **width** × **sign**.
  - The dominant invariant here: negative inputs frequently map to `INVALID_EXCEPTION|ERRNO_EDOM`; positive fractional inputs vary by rounding mode and representable width.
  - The hex-float sequences around `...p-1`, `...p0`, `...p1` are precision-sensitive probes to catch off-by-ULP rounding mistakes.

### Chunk 3: `chunk-8b923b55b7fe-00003-of-00004`

### `sources/base-system/glibc/math/libm-test-compat_ufromfp.inc` (chunk `00003-of-00004`)

**Purpose (from this chunk)**
- This chunk is a large compatibility test matrix for `ufromfp`, focused on rounding and representability boundaries.
- It validates unsigned conversion results across rounding modes and bit-width limits, especially at tie/near-tie fractional values.

**Important symbols / configuration**
- `TEST_fiu_U(ufromfp, x, rounding_mode, width, expected, flags)` appears to encode each test case.
- Rounding mode constants used heavily: `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
- Compile-time gating by precision: `#if MANT_DIG >= 53`, `>= 64`, `>= 113` to specialize for binary64/binary80+ precision cases.
- Result/behavior flags: `NO_INEXACT_EXCEPTION`, `INVALID_EXCEPTION`, `ERRNO_EDOM`, `ERRNO_UNCHANGED`.
- `IGNORE` marks cases where numeric result is not asserted (typically invalid/overflow cases).
- Uses `UINT_MAX` as an extreme width parameter.

**Dependencies**
- Depends on libm test harness macros and exception/errno checking framework.
- Depends on floating-point mode constants and platform precision macro `MANT_DIG`.
- Depends on C integer constants/types (`UINT_MAX`, `...LL` literals).

**Integration role**
- Acts as a generated/shared include fragment feeding the glibc math test runner for `ufromfp`.
- Ensures behavior consistency across architectures and long-double formats by conditioning tests on mantissa size.
- Covers compatibility semantics (errno + floating exceptions) in addition to numeric rounding.

**Observed risk areas**
- Very high-volume table: easy to introduce copy/paste or off-by-one expectation mistakes.
- Precision-conditional branches (`MANT_DIG`) can hide architecture-specific regressions if not tested on all targets.
- Tight dependence on exact exception/errno semantics can fail under non-default FP environment/toolchain quirks.
- Boundary-heavy values (`...7fffff...`, `...8p0`, `...800000...`) are fragile and should remain synchronized with spec/implementation changes.

**Study notes**
- The dataset systematically probes:
  - around half-way boundaries (`.7fff...`, `.8`, `.8000...`) to distinguish nearest/tie behavior;
  - small integer transitions (1/2/3/4) and larger thresholds (e.g., `0x100000`, `0x80000000`, `0x100000000`);
  - width cutoffs where overflow validity flips by rounding mode.
- A practical reading model for each row: “for value `x`, with rounding mode `r`, and target width `w`, assert either expected integer or invalid+`EDOM`.”
- This chunk ends mid-section (“overflow depends on rounding mode”), so final overflow cases continue in the next chunk.

### Chunk 4: `chunk-8b923b55b7fe-00004-of-00004`

## `sources/base-system/glibc/math/libm-test-compat_ufromfp.inc` (CHUNK `...00004-of-00004`)

### Purpose (observed in this chunk)
- Final tail of a compatibility test table for `ufromfp`, focused on boundary/overflow behavior for large floating inputs near `2^63` and `2^64-1`.
- Verifies rounding-mode-sensitive integer conversion semantics, including when conversion should succeed vs raise domain errors.

### Important symbols and configuration
- `TEST_fiu_U(...)`: per-case test entries (function, input value, rounding mode, width, expected output, expected exception/errno flags).
- Rounding selectors used heavily:
  - `FP_INT_UPWARD`, `FP_INT_DOWNWARD`, `FP_INT_TOWARDZERO`, `FP_INT_TONEARESTFROMZERO`, `FP_INT_TONEAREST`.
- Width parameter coverage includes `0`, `1`, `62`, `63`, `64`, `UINT_MAX` (stress for small/edge/max widths).
- Expected behavior flags:
  - success path: `NO_INEXACT_EXCEPTION | ERRNO_UNCHANGED`
  - failure path: `NO_INEXACT_EXCEPTION | INVALID_EXCEPTION | ERRNO_EDOM`
- Conditional precision gate: `#if MANT_DIG >= 72` adds extra near-boundary fractional cases (`...7fp0`, `...81p0`) for higher-precision formats.
- Execution plumbing:
  - `compat_ufromfp_test()` invokes `ALL_RM_TEST(... RUN_TEST_LOOP_fiu_U ...)`.
  - `do_test()` runs this only under `TEST_COMPAT(libm, COMPAT_VER, GLIBC_2_43)`.

### Dependencies and integration role
- Depends on surrounding test harness macros/types (`ALL_RM_TEST`, `RUN_TEST_LOOP_fiu_U`, `TEST_COMPAT`, exception/errno flag macros) defined elsewhere in libm test infra.
- Integrates as a version-gated compatibility regression suite entry for `GLIBC_2_43`, not unconditional core behavior testing.

### Risks / edge considerations
- Very macro-dense; correctness depends on shared macro semantics, so misdefined flags/macros could silently skew expectations.
- Architecture/format sensitivity: `MANT_DIG` branches mean behavior coverage differs by floating type precision.
- Boundary literals are extremely close to representational cliffs; accidental literal formatting changes can invalidate intent.

### Study notes
- This chunk is primarily “boundary matrix expansion”: same inputs across many rounding modes/bit widths to lock ABI-compatible outcomes.
- Key behavioral pattern:
  - Narrow widths often force `INVALID_EXCEPTION + EDOM`.
  - Width `64`/`UINT_MAX` permit specific saturated-looking results for in-range rounded values, but reject true overflow cases.
- Since this is chunk `4/4`, full interpretation of data structure setup/macros requires earlier file chunks.
