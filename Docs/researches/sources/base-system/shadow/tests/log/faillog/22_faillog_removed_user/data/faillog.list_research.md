# Research: sources/base-system/shadow/tests/log/faillog/22_faillog_removed_user/data/faillog.list

Source group: `group-006380-f63fb57b655f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/22_faillog_removed_user/data/faillog.list`

**Purpose**
- Static fixture file for a `shadow` test case (`22_faillog_removed_user`) related to `faillog` behavior after user removal.
- Represents a snapshot/listing of failed-login records expected by the test.

**Important symbols / configuration**
- Header line: `Login       Failures Maximum`
  - Defines column semantics for parser/assertion logic.
- Data rows:
  - `foo             1        0`
  - `baz             1        0`
- Implied meaning:
  - `Failures=1` for both listed accounts.
  - `Maximum=0` likely indicates no configured lockout threshold in this fixture context.

**Dependencies**
- Consumed by test harness logic under `shadow/tests/log/faillog/...`.
- Format-dependent on `faillog` textual output conventions (column order/spacing and labels).

**Integration role**
- Acts as golden/reference data used to verify whether removed users are excluded and remaining entries are reported correctly.
- Supports regression detection in account-removal + faillog record handling paths.

**Risks**
- Fragile to whitespace/column-format changes if assertions are strict string compares.
- Semantics can drift if upstream `faillog` output format changes (header wording, alignment, column widths).
- Minimal dataset (2 users) may miss edge cases (empty list, high failure counts, non-ASCII usernames).

**Study notes**
- Compare this fixture with sibling test data in nearby `faillog` cases to confirm expected inclusion/exclusion rules.
- Check whether test parser is whitespace-tolerant or exact-match based; this affects fixture maintenance strategy.

