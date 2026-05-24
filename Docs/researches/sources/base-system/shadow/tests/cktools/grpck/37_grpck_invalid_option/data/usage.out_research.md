# Research: sources/base-system/shadow/tests/cktools/grpck/37_grpck_invalid_option/data/usage.out

Source group: `group-004947-7f5f3da78277`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/grpck/37_grpck_invalid_option/data/usage.out`

**Purpose**
- Golden output fixture for a `grpck` CLI test case where an invalid long option (`--invalid`) is passed.
- Verifies that `grpck` reports the exact error string and prints usage/help text.

**Important Symbols / Configuration**
- Error line under test: `grpck: unrecognized option '--invalid'`.
- Usage signature under test: `Usage: grpck [options] [group [gshadow]]`.
- Option lines captured for exact matching:
  - `-h, --help`
  - `-r, --read-only`
  - `-R, --root CHROOT_DIR`
  - `-s, --sort`
- This fixture is whitespace- and newline-sensitive if compared verbatim in test harnesses.

**Dependencies**
- Depends on `grpck` runtime/help output format from the Shadow tools build.
- Depends on the test framework’s comparison strategy (exact match vs normalized match).

**Integration Role**
- Part of `shadow/tests/cktools/grpck/...` negative-option handling coverage.
- Acts as a regression guard for CLI diagnostics and help text stability.

**Risks**
- Fragile against upstream wording/formatting tweaks (indentation, wrapping, punctuation).
- Locale differences could break expectations if tests are not forced to `C` locale.
- Any option/help text refactor may cause unrelated failures in this fixture-based test.

**Study Notes**
- This file documents current expected UX for invalid option handling in `grpck`.
- When updating CLI help text, this fixture likely must be updated in lockstep with the test assertion.

