# Research: sources/base-system/shadow/tests/log/faillog/21_faillog-r-u_range/data/faillog.list

Source group: `group-006376-9951727f8ed0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/21_faillog-r-u_range/data/faillog.list`

**Purpose**
- Static test data fixture for a Shadow `faillog` test case (`21_faillog-r-u_range`).
- Represents expected faillog table output for selected users and failure counters.

**Important symbols / configuration**
- Header fields: `Login`, `Failures`, `Maximum`.
- Rows:
  - `bar`: `Failures=0`, `Maximum=0`
  - `foo`: `Failures=0`, `Maximum=0`
  - `baz`: `Failures=1`, `Maximum=0`
- Formatting appears column-aligned, suggesting output comparison may be whitespace-sensitive.

**Dependencies**
- Consumed by test harness under `tests/log/faillog/...`; likely compared against command output from `faillog` with `-r` / `-u` range behavior.
- Depends on deterministic user ordering and stable textual formatting from the command under test.

**Integration role**
- Golden/output reference used to validate that only targeted users appear and that failure counts match expected state in this scenario.
- Supports regression detection in CLI output and range-filter logic.

**Risks**
- Brittle if upstream output formatting (spacing, headers, alignment) changes.
- Locale or environment differences could break strict text matching.
- Semantics of `Maximum=0` may be misread if test intent is undocumented elsewhere.

**Study notes**
- Confirm whether comparator is exact text match vs normalized columns.
- Check neighboring fixtures/cases to infer expected sorting and user-selection rules for `-u` ranges.
- Track where `baz`’s single failure is seeded in setup to understand end-to-end test intent.

