# Research: sources/base-system/shadow/tests/chage/04_chsh_usage_invalid_option/data/usage.out

Source group: `group-004559-7bc40efb27c6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chage/04_chsh_usage_invalid_option/data/usage.out`

**Purpose**
- Golden/expected output fixture for a `chage` invalid-option case (`-Z`), including the error line and full usage/help text.

**Important symbols / configuration**
- Error sentinel: `chage: invalid option -- 'Z'`.
- Usage signature: `Usage: chage [options] LOGIN`.
- Enumerated supported options in this snapshot: `-d -E -h -I -l -m -M -R -W` with long forms and wrapped descriptions.
- Output is plain English and formatting-sensitive (spacing/line wraps included in fixture).

**Dependencies**
- Test behavior depends on `chage` CLI parser output format (likely getopt-based behavior).
- Depends on deterministic locale/output settings in test execution (expects English strings).
- Consumed by test harness diff/compare logic against command stderr/stdout capture.

**Integration role**
- Acts as a regression contract for UX/CLI compatibility when invalid flags are passed.
- Ensures both error preamble and help text remain stable for this scenario.

**Risks**
- Fragile to harmless upstream text edits (wrapping, spacing, punctuation, option order).
- Locale drift can cause false failures if not pinned (e.g., non-`C` locale).
- New/removed options in `chage` require fixture updates even if core behavior is unchanged.

**Study notes**
- Treat this as snapshot-based CLI contract data, not executable logic.
- When tests fail here, first check: locale, `chage --help` changes, and parser error formatting changes.
- Path name includes `chsh` while content is `chage`; verify whether that naming mismatch is intentional in the suite.

