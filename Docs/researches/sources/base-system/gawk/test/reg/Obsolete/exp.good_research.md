# Research: sources/base-system/gawk/test/reg/Obsolete/exp.good

Source group: `group-002190-e6d17fb9bf2b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/gawk/test/reg/Obsolete/exp.awk`
- **Purpose**: AWK test program exercising `exp()` at three points: normal (`0`), extreme overflow-ish (`1000000`), and regular fractional input (`0.5`).
- **Important symbols/configuration**: Single `BEGIN` block; no input processing; uses built-in `exp()` and prints three space-separated results.
- **Dependencies**: GNU awk runtime math library behavior, floating-point handling, and warning emission path.
- **Integration role**: Producer script for regression test pair with `exp.in` (empty stdin) and `exp.good` (expected stdout/stderr transcript).
- **Risks**: Output format and wording can vary by platform/libm/localization; extreme argument may produce `Inf` or implementation-specific overflow text.
- **Study notes**: Useful for understanding legacy numeric-domain diagnostics and mixed stdout/stderr ordering expectations in gawk tests.

### `sources/base-system/gawk/test/reg/Obsolete/exp.good`
- **Purpose**: Golden expected output for `exp.awk` regression.
- **Important symbols/configuration**: Encodes warning text with source location (`reg/exp.awk:1`) and expected numeric outputs (`1`, `Inf`, `1.64872`).
- **Dependencies**: Exact gawk warning formatter and numeric pretty-printing rules.
- **Integration role**: Comparator target in test harness; validates both warning emission and value rendering.
- **Risks**: Brittle against path changes, message wording updates, precision/rounding differences, and stderr/stdout interleaving differences.
- **Study notes**: Presence of warning inline with numeric output suggests harness may merge streams; check harness behavior when modernizing.

### `sources/base-system/gawk/test/reg/Obsolete/exp.in`
- **Purpose**: Empty input fixture for `exp.awk`.
- **Important symbols/configuration**: No content; test relies entirely on `BEGIN`.
- **Dependencies**: None beyond harness convention of supplying `.in` files.
- **Integration role**: Completes standard test triplet pattern (`.awk`, `.in`, `.good`) for uniform runner logic.
- **Risks**: Minimal; only risk is accidental non-empty edits changing semantics unexpectedly.
- **Study notes**: Confirms this is a startup-time functional test, not record-processing behavior.

### `sources/base-system/gawk/test/reg/Obsolete/log.awk`
- **Purpose**: AWK test program exercising `log()` with edge/domain cases and normal positive input.
- **Important symbols/configuration**: `BEGIN` block calls `log(0)`, `log(-1)`, `log(100)` and prints results.
- **Dependencies**: gawk math built-ins, floating-point special values (`-Inf`, `NaN`), and domain warning/error plumbing.
- **Integration role**: Source script for regression verified by `log.good` with empty stdin `log.in`.
- **Risks**: Highly sensitive to libm/domain-error behavior and textual diagnostics (`SING`/`DOMAIN`) that may differ across systems.
- **Study notes**: Captures both numerical outputs and low-level math-error signaling, making it a compatibility-focused legacy test.

### `sources/base-system/gawk/test/reg/Obsolete/log.good`
- **Purpose**: Golden expected transcript for `log.awk` edge-case behavior.
- **Important symbols/configuration**: Includes math error lines (`log: SING error`, `log: DOMAIN error`), gawk warning with location, and numeric outputs (`-Inf`, `NaN`, `4.60517`).
- **Dependencies**: Exact diagnostic text/ordering from gawk + underlying math layer.
- **Integration role**: Assertion artifact for regression harness to detect behavior drift in warning/error handling.
- **Risks**: Very brittle across libc/libm implementations, locale, and potential gawk message refactors.
- **Study notes**: Demonstrates historical expectation that math library diagnostics may surface directly in test output.

### `sources/base-system/gawk/test/reg/Obsolete/log.in`
- **Purpose**: Empty stdin fixture for `log.awk`.
- **Important symbols/configuration**: Empty file; behavior is driven solely by `BEGIN`.
- **Dependencies**: None besides harness file-discovery conventions.
- **Integration role**: Keeps test layout consistent with suite conventions.
- **Risks**: Negligible; accidental content would not affect `BEGIN` execution but may confuse intent.
- **Study notes**: Signals this test is purely function/diagnostic validation, not data-driven AWK processing.

