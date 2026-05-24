# Research: sources/base-system/shadow/tests/chage/07_chsh_usage-l_exclusive/data/usage.out

Source group: `group-004568-28157b03a054`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/chage/07_chsh_usage-l_exclusive/data/usage.out`

### Purpose
Golden output fixture for a `chage` test case validating that `-l/--list` is exclusive and cannot be combined with other flags.  
The first line captures the specific error message, followed by full usage/help text.

### Important symbols / configuration
- Error string: `chage: do not include "l" with other flags`
- Command synopsis: `Usage: chage [options] LOGIN`
- Option set documented in fixture:
  - Mutating/account-aging flags: `-d`, `-E`, `-I`, `-m`, `-M`, `-W`
  - Non-mutating/help flags: `-h`, `-l`
  - Environment/root-context flag: `-R` (`--root CHROOT_DIR`)

### Dependencies
- Depends on `chage` CLI behavior and exact emitted text formatting (line breaks, spacing, option descriptions).
- Used by test harness logic that compares command output against this expected file.

### Integration role
- Acts as regression guard for argument-parsing rules in `chage`.
- Ensures both:
  - semantic behavior (rejecting `-l` mixed with other flags), and
  - user-facing UX consistency (stable help/usage output).

### Risks
- High brittleness: small upstream wording/formatting changes can fail tests even if behavior is still correct.
- Locale sensitivity risk if tests run under non-C locale and output is translated.
- Path name includes `07_chsh_usage-l_exclusive` while content is `chage`; possible naming inconsistency that can confuse maintainers.

### Study notes
- Treat this as an output-contract fixture, not executable logic.
- When debugging failures, separate:
  1. real parser regression (missing exclusivity check),
  2. expected-text drift (help text updates),
  3. environment issues (locale/whitespace differences).

