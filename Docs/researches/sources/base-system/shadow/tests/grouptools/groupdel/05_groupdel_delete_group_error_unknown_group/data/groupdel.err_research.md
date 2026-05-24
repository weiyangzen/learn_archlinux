# Research: sources/base-system/shadow/tests/grouptools/groupdel/05_groupdel_delete_group_error_unknown_group/data/groupdel.err

Source group: `group-006136-2f1a0a7b7c0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupdel/05_groupdel_delete_group_error_unknown_group/data/groupdel.err`

**Purpose**
- Golden stderr fixture for a `groupdel` test case where deletion is attempted on a non-existent group (`foo`).

**Important symbols / configuration**
- Literal expected message:
  - `groupdel: group 'foo' does not exist`
- Encodes exact wording, quoting style, and newline-sensitive output for assertion.

**Dependencies**
- Consumed by the surrounding test harness in `shadow` grouptools tests.
- Implicitly depends on `groupdel` emitting this exact diagnostic text in the tested locale/environment.

**Integration role**
- Acts as expected-error baseline in the case `05_groupdel_delete_group_error_unknown_group`.
- Verifies failure-path UX/CLI contract for unknown-group handling.

**Risks**
- Brittle against upstream message wording changes, punctuation/quote differences, or localization.
- If tests run under non-C locale, mismatch risk increases.

**Study notes**
- Treat as snapshot/contract test data, not executable logic.
- When failures occur, compare stderr normalization, locale settings, and shadow version message templates first.

