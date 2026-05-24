# Research: sources/base-system/shadow/tests/log/faillog/25_faillog-r-u_removed_user/data/faillog.list

Source group: `group-006392-a59193f1fa4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/faillog/25_faillog-r-u_removed_user/data/faillog.list`

**Purpose**
- Static test fixture capturing expected `faillog` listing output for a specific shadow test case (`faillog-r-u_removed_user` from path context).
- Serves as a golden-output baseline for assertions in the test harness.

**Important symbols / configuration**
- Tabular header: `Login`, `Failures`, `Maximum`.
- Rows include system and test users (`root`, `daemon`, `...`, `foo`, `baz`).
- All entries show `Failures = 0` and `Maximum = 0`.
- Text layout (column spacing/alignment) appears significant and likely part of comparison behavior.

**Dependencies**
- Depends on `faillog` output format and account dataset prepared by the test.
- Implicit dependency on deterministic locale/formatting (English header and spacing).
- Used by surrounding test scripts in the same test directory tree.

**Integration role**
- Acts as expected-output data in integration/regression testing for shadow’s login failure log behavior.
- Confirms which accounts appear in listing and the numeric fields for each account under this scenario.

**Risks**
- Brittle to harmless formatting changes (whitespace, alignment, header text).
- Brittle to environment-driven differences (locale, distro account defaults/order).
- If account provisioning changes, this fixture can fail even when core logic is correct.

**Study notes**
- To fully understand intent of “removed_user,” inspect the test driver script in the same case directory and compare with sibling fixtures.
- Verify whether assertion is strict full-text compare vs normalized parse; this determines maintenance sensitivity.

