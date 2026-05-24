# Research: sources/base-system/shadow/tests/log/faillog/04_faillog_multiple/data/faillog.list

Source group: `group-006320-d5b2c6804a6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/04_faillog_multiple/data/faillog.list`

### Purpose
Static fixture representing expected `faillog` listing output for a “multiple users” failure scenario.

### Important symbols / configuration
- Header line: `Login       Failures Maximum`
- Rows:
  - `bar  1  0`
  - `foo  1  0`
  - `baz  1  0`
- Encodes three users with exactly one recorded failure each and `Maximum` set to `0`.

### Dependencies
- Consumed by the surrounding test case under `tests/log/faillog/04_faillog_multiple`.
- Depends on exact text formatting (column order, spacing, blank lines) matching what the test harness/parser expects.

### Integration role
Acts as golden output (or input baseline) for validating multi-user faillog behavior in the Shadow test suite.

### Risks
- Whitespace-sensitive comparisons may fail from minor formatting edits.
- Ambiguity of `Maximum=0` semantics is not documented in-file.
- User row ordering may be relied on by tests; reordering could create false negatives.

### Study notes
- Verify whether the harness performs exact string comparison vs normalized parsing.
- Cross-check sibling fixtures/cases to confirm ordering and spacing conventions are intentional.
- If failures occur, inspect locale/format differences in `faillog` output generation first.

