# Research: sources/base-system/shadow/tests/log/faillog/16_faillog_extra_arg/data/usage.out

Source group: `group-006357-3268cefb7639`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/log/faillog/16_faillog_extra_arg/data/usage.out`

### Purpose
Golden/expected output fixture for a `faillog` CLI test case where an extra positional argument (`foo`) is passed. It captures both:
- the error line: `faillog: unexpected argument: foo`
- the full usage/help text shown afterward.

### Important symbols / configuration
- Program name: `faillog`
- Error token under test: `unexpected argument: foo`
- Usage contract: `Usage: faillog [options]`
- Option surface documented in output:
  - `-a/--all`
  - `-h/--help`
  - `-l/--lock-secs SEC`
  - `-m/--maximum MAX`
  - `-r/--reset`
  - `-R/--root CHROOT_DIR`
  - `-t/--time DAYS`
  - `-u/--user LOGIN/RANGE`

### Dependencies
- Depends on `faillog` argument-parsing behavior and exact help formatting.
- Consumed by the Shadow test harness as a text comparison artifact (expected stdout/stderr content for this case).

### Integration role
- Part of `tests/log/faillog/16_faillog_extra_arg/...`, so it validates regression-sensitive CLI UX for invalid extra args.
- Ensures parser rejects unexpected positional inputs and prints canonical usage/options text.

### Risks
- High brittleness to formatting changes (spacing, line wrapping, punctuation, option descriptions).
- Potential fragility across localization or message wording updates.
- If option set evolves, this fixture must be updated to avoid false failures.

### Study notes
- This file defines a strict CLI error/usage contract, not business logic.
- Good target when auditing backward compatibility of `faillog` command-line behavior.

