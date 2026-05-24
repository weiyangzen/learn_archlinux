# Research: sources/base-system/shadow/tests/usertools/usermod/27_usermod-e_invalid1/data/usermod.err

Source group: `group-008121-e877549d5410`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/27_usermod-e_invalid1/data/usermod.err`

**Purpose**
- Golden/fixture stderr output for a negative `usermod -e` test case (`invalid1`), asserting that `-2` is rejected as an invalid date.

**Important symbols / configuration**
- Exact expected line:
  - `usermod: invalid date '-2'`
- No additional config is present in this file; behavior is encoded as a literal error string match.

**Dependencies**
- Depends on `usermod` emitting this exact diagnostic text for invalid date input.
- Implicit dependency on test harness comparison logic (likely byte/line exact match).
- Implicit locale dependency: expected message is English.

**Integration role**
- Acts as an oracle for stderr validation in the `27_usermod-e_invalid1` test dataset.
- Helps guard CLI validation semantics for account expiry date parsing.

**Risks**
- Brittle to upstream message wording/punctuation changes.
- Locale/environment changes could break test even if behavior is correct.
- If stderr formatting changes (prefix, quotes, newline handling), test may fail spuriously.

**Study notes**
- Treat this as a behavior contract for user-facing diagnostics, not parser internals.
- Cross-check sibling fixtures for `usermod -e` to map accepted/rejected date formats and error taxonomy.

