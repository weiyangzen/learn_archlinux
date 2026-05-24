# Research: sources/base-system/shadow/tests/log/lastlog/16_lastlog_extra_arg/data/usage.out

Source group: `group-006567-ff7c9b1e964f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/lastlog/16_lastlog_extra_arg/data/usage.out`

**Purpose**
- Golden-output fixture for a `lastlog` CLI test case where an unexpected positional argument (`foo`) is passed.
- Captures the expected stderr/help text: error line plus usage/options block.

**Important symbols / configuration**
- Exact diagnostic string: `lastlog: unexpected argument: foo`.
- Usage header: `Usage: lastlog [options]`.
- Documented options in this fixture:
  - `-b, --before DAYS`
  - `-h, --help`
  - `-R, --root CHROOT_DIR`
  - `-t, --time DAYS`
  - `-u, --user LOGIN`
- Formatting (line breaks, spacing, trailing blank line) is likely significant for test comparison.

**Dependencies**
- Depends on `lastlog` argument parsing behavior and help-text generator in the built `shadow` toolchain.
- Consumed by the test harness for output matching (typically exact or near-exact diff).

**Integration role**
- Acts as expected output data for test `16_lastlog_extra_arg`, validating UX and error handling when extra args are supplied.
- Helps prevent regressions in CLI parsing and help text consistency.

**Risks**
- Fragile against benign text changes (wording, alignment, option order, punctuation).
- Locale/i18n changes can break comparisons if tests are not forced to a fixed locale.
- If parser behavior changes (e.g., different error prefix), this fixture can fail even when functionality remains acceptable.

**Study notes**
- Verify companion test driver/assertions to confirm whether matching is exact byte-for-byte.
- Check surrounding `lastlog` tests for shared conventions on stderr vs stdout and locale settings.
- If updating CLI help intentionally, update this fixture in lockstep with related expected outputs.

