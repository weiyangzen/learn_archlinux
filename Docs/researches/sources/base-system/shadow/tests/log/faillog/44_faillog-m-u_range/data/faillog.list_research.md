# Research: sources/base-system/shadow/tests/log/faillog/44_faillog-m-u_range/data/faillog.list

Source group: `group-006467-00ef9b0f9111`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/44_faillog-m-u_range/data/faillog.list`

**Purpose**
- Static test fixture for a `shadow` test case around `faillog` (`-m` with `-u` range, per path naming).
- Encodes expected tabular faillog state/output for three users.

**Important symbols / configuration**
- Header columns: `Login`, `Failures`, `Maximum`.
- Entries:
  - `bar`: failures `1`, maximum `10`
  - `foo`: failures `1`, maximum `10`
  - `baz`: failures `1`, maximum `0` (important edge value)
- The `Maximum=0` row is likely validating special semantics (e.g., disabled/no limit behavior) in range updates.

**Dependencies**
- Consumed by the test harness under `shadow/tests` (exact comparator likely checks content/format).
- Implicitly tied to `faillog` output formatting and locale assumptions (English header text).

**Integration role**
- Acts as baseline/expected data for test `44_faillog-m-u_range`, helping verify that applying max-failure changes over a user range affects selected accounts and preserves/sets intended values.

**Risks**
- Formatting brittleness: spacing/alignment changes can fail tests even if values are correct.
- Locale sensitivity: translated headers would break strict text matching.
- Semantics ambiguity of `Maximum=0` if behavior differs across versions/build options.

**Study notes**
- Treat as golden data, not logic.
- When debugging failures, check both numeric fields and exact table rendering.
- `baz` is the key edge-case row to inspect first.

