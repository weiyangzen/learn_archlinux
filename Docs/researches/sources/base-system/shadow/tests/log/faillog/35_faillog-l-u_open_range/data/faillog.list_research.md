# Research: sources/base-system/shadow/tests/log/faillog/35_faillog-l-u_open_range/data/faillog.list

Source group: `group-006432-5898a5823977`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/35_faillog-l-u_open_range/data/faillog.list`

**Purpose**
- Static fixture for a `shadow` test case around `faillog -l -u` behavior (`open_range` scenario).
- Captures expected formatted faillog listing output for a small user set.

**Important symbols / configuration**
- Header line: `Login       Failures Maximum`.
- Rows:
  - `bar  1  0`
  - `foo  1  0`
  - `baz  1  0`
- Implied semantics from table shape:
  - `Failures` count is `1` for each listed user.
  - `Maximum` is `0` for each listed user.
- Includes blank lines and spacing alignment, which are likely significant for exact-output comparison tests.

**Dependencies**
- Consumed by the surrounding test harness in `tests/log/faillog/35_faillog-l-u_open_range`.
- Depends on `faillog` output format stability (column names/order/spacing).

**Integration role**
- Acts as expected-output oracle for regression testing.
- Verifies that selected users appear with correct counters and formatting under the tested command/options.

**Risks**
- Brittle to cosmetic output changes (column widths, whitespace, trailing spaces, blank lines).
- Locale/i18n changes could break header matching if test is not locale-pinned.
- If parser normalizes whitespace differently, this fixture may not match despite semantically correct output.

**Study notes**
- Treat as golden output, not source of truth for business logic.
- When investigating failures, compare both content and exact formatting.
- Check whether test runner performs strict byte comparison or whitespace-tolerant matching before editing this fixture.

