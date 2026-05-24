# Research: sources/base-system/util-linux/tests/ts/look/separator

Source group: `group-009457-9c6162bc92de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/util-linux/tests/ts/look/separator`

### Purpose
Shell test case for util-linux `look` command behavior with separator-containing tokens, specifically validating lookup of `apple-pie` from a small custom dictionary file.

### Important symbols / configuration
- `TS_TOPDIR="${0%/*}/../.."`: resolves test-suite root relative to script location.
- `TS_DESC="separator"`: test description label.
- `. "$TS_TOPDIR"/functions.sh`: imports shared test harness helpers.
- `ts_init "$*"` / `ts_finalize`: standard test lifecycle hooks.
- `ts_check_test_command "$TS_CMD_LOOK"`: ensures `look` binary path/command is available before running.
- `$TS_CMD_LOOK apple-pie $TS_TOPDIR/ts/look/words >> "$TS_OUTPUT"`: core assertion action; runs lookup against fixture dictionary and appends output to harness output log.
- Embedded warning comments document an external precondition: `look` expects dictionary-order sorting in word lists.

### Dependencies
- Bash runtime.
- util-linux test harness (`functions.sh`, `TS_*` env vars such as `TS_CMD_LOOK`, `TS_OUTPUT`).
- Fixture file: `ts/look/words`.
- `look` implementation under test.

### Integration role
This is a focused regression/behavioral test within `tests/ts/look/`, exercising handling of non-alphabetic separators (`-`) in searchable entries. It complements broader `look` tests by checking token forms beyond plain words.

### Risks / limitations
- No explicit expected-output check is visible in this file; pass/fail likely depends on harness diffing against baseline elsewhere.
- Relies on locale/collation assumptions noted in comments (dictionary order); mismatches could cause flaky behavior in broader scenarios.
- Very small fixture may miss edge cases (case-folding, punctuation variants, prefix ambiguity).

### Study notes
- To understand true assertion criteria, inspect harness comparison logic in `functions.sh` and expected outputs for this test group.
- The warning comment is key: `look` behavior is tightly tied to sorted input format, so fixture preparation quality matters as much as command invocation.

---

## FILE: `sources/base-system/util-linux/tests/ts/look/words`

### Purpose
Minimal dictionary fixture used by `separator` test.

### Important symbols / configuration
Contents:
- `apple`
- `apple-pie`
- `oranges`

### Dependencies
Consumed directly by `look` test script (`separator`) as the input word list.

### Integration role
Provides controlled lexical data to verify that `look` can find hyphenated entries (`apple-pie`) while coexisting with related prefixes (`apple`).

### Risks / limitations
- Tiny dataset limits coverage of sorting/collation and punctuation breadth.
- If ordering expectations change (locale or dictionary-order constraints), this fixture may no longer represent realistic production dictionaries.

### Study notes
- File order appears already dictionary-like for this mini set, matching the test script’s warning about required ordering.
- Useful as a canonical minimal repro fixture when debugging separator handling in `look`.

