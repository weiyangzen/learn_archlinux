# Research: sources/base-system/gawk/test/reg/exp-eq.good

Source group: `group-002189-da1cd42b69ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/gawk/test/reg/exp-eq.awk`
- **Purpose:** Regression test for exponentiation-assignment behavior on record `$0` and resulting field recomputation.
- **Important symbols/config:** `$0 ^= 3` (raise current record numeric value to power 3, assign back), `print $1`.
- **Dependencies:** AWK numeric-string coercion; default field splitting (whitespace); support for `^=` operator.
- **Integration role:** Paired with `exp-eq.in` and `exp-eq.good` in the `test/reg` harness to validate expression semantics.
- **Risks:** Operator/assignment parsing and `$0` reassignment side effects can differ across awk implementations.
- **Study notes:** Key behavior under test is that modifying `$0` updates fields, so `$1` reflects transformed record.

## `sources/base-system/gawk/test/reg/exp-eq.good`
- **Purpose:** Expected output baseline for `exp-eq.awk`.
- **Important symbols/config:** Lines `1`, `8`, `27`.
- **Dependencies:** Must match exact stdout from running script against `.in`.
- **Integration role:** Golden file used by regression comparator.
- **Risks:** Any formatting mismatch (extra spaces/newlines) breaks test even if math is correct.
- **Study notes:** Confirms `1^3`, `2^3`, `3^3` and correct field output after `$0` assignment.

## `sources/base-system/gawk/test/reg/exp-eq.in`
- **Purpose:** Input dataset for `exp-eq.awk`.
- **Important symbols/config:** Three single-field numeric records: `1`, `2`, `3`.
- **Dependencies:** Read as records with default `RS`/`FS`.
- **Integration role:** Deterministic fixture feeding exponentiation assignment test.
- **Risks:** Non-numeric or multi-field input would test different semantics.
- **Study notes:** Minimal fixture isolates expression/operator behavior from parsing complexity.

## `sources/base-system/gawk/test/reg/func.awk`
- **Purpose:** Negative test for undefined function call handling.
- **Important symbols/config:** `BEGIN { print dummy(1) }` with no `dummy` definition.
- **Dependencies:** gawk semantic check for function existence.
- **Integration role:** Should trigger fatal diagnostic validated by `func.good`.
- **Risks:** Error phase/timing (parse-time vs execution-time) can vary by implementation.
- **Study notes:** Ensures missing function is not silently treated as variable/other construct.

## `sources/base-system/gawk/test/reg/func.good`
- **Purpose:** Expected diagnostic output for undefined function in `func.awk`.
- **Important symbols/config:** Fatal message: function `dummy` not defined.
- **Dependencies:** Stable diagnostic wording/path format from test harness environment.
- **Integration role:** Golden stderr expectation for regression check.
- **Risks:** Message text/path prefix changes can cause brittle failures.
- **Study notes:** Confirms severity is `fatal`, not warning.

## `sources/base-system/gawk/test/reg/func.in`
- **Purpose:** Empty input fixture for `func.awk`.
- **Important symbols/config:** No records.
- **Dependencies:** Script runs in `BEGIN`, so input is intentionally irrelevant.
- **Integration role:** Keeps test focused on compile/semantic function resolution.
- **Risks:** None significant; only harness file presence matters.
- **Study notes:** Good example of BEGIN-only error test design.

## `sources/base-system/gawk/test/reg/func2.awk`
- **Purpose:** Negative syntax/semantic test for function call with space before `(`.
- **Important symbols/config:** `function dummy() { ; }` then `print dummy (1)` in `BEGIN`.
- **Dependencies:** gawk parser rule distinguishing function call tokens from variable/array usage.
- **Integration role:** Validates that spaced call form is rejected with specific diagnostic.
- **Risks:** Other awk variants may accept or interpret differently, so portability is limited.
- **Study notes:** Demonstrates AWK’s strict no-space convention in function invocation context.

## `sources/base-system/gawk/test/reg/func2.good`
- **Purpose:** Expected error output for spaced function call in `func2.awk`.
- **Important symbols/config:** Error text about space between function name and `(` or variable/array usage.
- **Dependencies:** Diagnostic wording consistency.
- **Integration role:** Golden stderr for parser/semantic regression.
- **Risks:** Multi-line error formatting is fragile under message changes.
- **Study notes:** Captures disambiguation rule explicitly in user-facing error.

## `sources/base-system/gawk/test/reg/func2.in`
- **Purpose:** Empty input fixture for `func2.awk`.
- **Important symbols/config:** No content.
- **Dependencies:** `BEGIN` block triggers error without reading input.
- **Integration role:** Minimal harness companion file for consistency with test framework conventions.
- **Risks:** None beyond harness expectations.
- **Study notes:** Reinforces that this is a parser/semantic test, not data-processing behavior.

