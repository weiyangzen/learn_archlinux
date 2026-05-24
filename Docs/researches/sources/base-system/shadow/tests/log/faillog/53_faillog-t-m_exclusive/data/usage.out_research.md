# Research: sources/base-system/shadow/tests/log/faillog/53_faillog-t-m_exclusive/data/usage.out

Source group: `group-006500-c66fd38866fb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/53_faillog-t-m_exclusive/data/usage.out`

### Purpose
Captured `faillog` CLI help text used as test fixture data. In this test path (`53_faillog-t-m_exclusive`), it likely anchors expected option surface/format for validation of argument behavior (especially `-t` and `-m` exclusivity semantics inferred from directory name, not from file content itself).

### Important symbols / configuration surfaced
- Core command: `faillog [options]`
- User-scope and listing:
  - `-a/--all`
  - `-u/--user LOGIN/RANGE`
  - `-t/--time DAYS`
- Mutation/security controls:
  - `-m/--maximum MAX`
  - `-l/--lock-secs SEC`
  - `-r/--reset`
- Environment/root handling:
  - `-R/--root CHROOT_DIR`
- Help:
  - `-h/--help`

### Dependencies
- Depends on `faillog` exposing this exact/near-exact help contract.
- In test context, likely consumed by comparison logic in surrounding test scripts/harness (not shown here).

### Integration role
- Acts as static expected output artifact for regression testing of command usage/help text and supported flags.
- Helps detect CLI drift (renamed options, removed flags, wording/format changes) that could break scripts or documented behavior.

### Risks
- Help-text fixtures are brittle: minor formatting or wording changes can fail tests without functional regressions.
- Localization differences could invalidate exact string comparisons if locale is not pinned.
- If tests assert full-text equality, upstream doc/help cleanup may create noisy failures.

### Study notes
- Check whether harness uses strict diff or pattern-based matching; prefer semantic assertions on options over full prose where possible.
- Correlate with test name `faillog-t-m_exclusive` to confirm which options are expected to be mutually exclusive and how this fixture is used in that assertion path.

