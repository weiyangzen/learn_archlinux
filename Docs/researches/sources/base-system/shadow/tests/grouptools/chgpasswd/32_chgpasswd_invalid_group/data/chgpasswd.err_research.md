# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/32_chgpasswd_invalid_group/data/chgpasswd.err

Source group: `group-005745-ff13f7fa11e0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/chgpasswd/32_chgpasswd_invalid_group/data/chgpasswd.err`

**Purpose**
- Expected stderr fixture for a `chgpasswd` negative test case (`32_chgpasswd_invalid_group`).
- Captures behavior when input references a non-existent group (`bar`), and confirms transactional rollback messaging.

**Important Symbols / Configuration**
- Error lines:
  - `chgpasswd: line 2: group 'bar' does not exist`
  - `chgpasswd: error detected, changes ignored`
- Implies parser tracks input line numbers and reports the offending group name.
- Confirms “fail-and-ignore-changes” semantics on detected input errors.

**Dependencies**
- Consumed by the test harness that compares actual `chgpasswd` stderr to this golden file.
- Depends on stable error text formatting from `chgpasswd` implementation (wording, punctuation, line numbering).

**Integration Role**
- Acts as an assertion artifact ensuring invalid group references are rejected and no partial updates are applied.
- Supports regression detection in CLI diagnostics and safety behavior.

**Risks**
- Brittle against upstream wording/localization changes (even if behavior is correct).
- Line-number dependency can break if test input structure changes.
- If output format changes intentionally, fixture must be updated in lockstep.

**Study Notes**
- Treat this as a golden-output contract, not business logic.
- When reviewing failures, distinguish semantic regressions (accepting invalid groups / partial writes) from cosmetic message drift.
- Related artifacts to inspect next: test input file and harness compare mode (exact vs normalized match).

