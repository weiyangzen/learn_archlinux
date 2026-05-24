# Research: sources/base-system/shadow/tests/log/lastlog/02_lastlog_usage/data/usage.out

Source group: `group-006525-1d409fa19233`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/log/lastlog/02_lastlog_usage/data/usage.out](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/02_lastlog_usage/data/usage.out)

- **Purpose**: Golden output fixture for a `lastlog` usage/help test. It captures the expected CLI help text format and option list.
- **Important symbols/configuration**: Documents supported flags and argument placeholders:
  - `-b, --before DAYS`
  - `-h, --help`
  - `-R, --root CHROOT_DIR`
  - `-t, --time DAYS`
  - `-u, --user LOGIN`
- **Dependencies**: Indirectly depends on `lastlog` binary behavior and the test harness that compares command output against this file.
- **Integration role**: Acts as a regression oracle in `shadow` test suite (`02_lastlog_usage`), ensuring help text remains stable and complete.
- **Risks**:
  - Tests may fail on harmless wording/spacing changes (high brittleness for exact-text matching).
  - Locale or formatting differences could break comparisons if test setup is not locale-pinned.
- **Study notes**:
  - Confirms `lastlog` supports both age filters (`--before`, `--time`) plus user-scoped query and chroot root override.
  - Useful for mapping expected user-facing interface without reading implementation code.

