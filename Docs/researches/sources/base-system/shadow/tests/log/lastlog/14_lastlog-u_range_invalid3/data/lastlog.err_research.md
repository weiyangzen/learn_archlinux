# Research: sources/base-system/shadow/tests/log/lastlog/14_lastlog-u_range_invalid3/data/lastlog.err

Source group: `group-006561-6dd9ed90d10d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/lastlog/14_lastlog-u_range_invalid3/data/lastlog.err`

### Purpose
Fixture file capturing expected stderr output for a negative test case where `lastlog` receives an invalid `-u` user/range argument (`-foo`).

### Important symbols / configuration
- Literal expected message: `lastlog: Unknown user or range: -foo`
- Encodes CLI validation behavior for `lastlog -u ...` parsing.
- Test case naming (`14_lastlog-u_range_invalid3`) implies this is one of multiple invalid-range variants.

### Dependencies
- Consumed by the shadow test harness (likely diff/compare against actual stderr).
- Depends on stable wording in `lastlog` error-reporting code; any message text change can break the test.

### Integration role
- Acts as a golden-output artifact for regression testing.
- Confirms that invalid user/range input is rejected with a specific diagnostic, helping lock down user-facing error semantics.

### Risks
- Fragile to localization/i18n changes or punctuation/text edits.
- If upstream changes error formatting while behavior remains correct, this test may fail noisily (false negative).

### Study notes
- Pair with the corresponding test driver in `14_lastlog-u_range_invalid3` to confirm invocation and exit-code expectations.
- When updating CLI diagnostics, update this fixture and sibling invalid-range fixtures consistently.

