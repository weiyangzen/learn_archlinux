# Research: sources/base-system/shadow/tests/grouptools/gpasswd/66_gpasswd_usage_2_groups/data/usage.out

Source group: `group-005995-3ccdbddc98e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/gpasswd/66_gpasswd_usage_2_groups/data/usage.out`

**Purpose**
- Golden/fixture output for a `gpasswd` usage/help test case (`66_gpasswd_usage_2_groups`).
- Captures the expected CLI help text when `gpasswd` is invoked in a usage/error path.

**Important symbols / configuration**
- Command synopsis: `Usage: gpasswd [option] GROUP`
- Documented options and semantics:
  - `-a/--add USER`
  - `-d/--delete USER`
  - `-h/--help`
  - `-Q/--root CHROOT_DIR`
  - `-r/--remove-password`
  - `-R/--restrict`
  - `-M/--members USER,...`
  - `-A/--administrators ADMIN,...`
- Behavioral rule explicitly encoded in text:
  - “Except for the `-A` and `-M` options, the options cannot be combined.”

**Dependencies**
- Depends on `gpasswd` argument/help implementation matching this exact wording/format.
- Depends on test harness diff/compare logic (likely exact text comparison against this file).

**Integration role**
- Acts as regression guard for user-facing CLI contract:
  - option names
  - wording
  - ordering/layout
  - combination rule messaging

**Risks**
- High brittleness to harmless formatting changes (spacing, wrapping, punctuation).
- Locale/i18n changes could break tests if output becomes translated.
- Option-set evolution in `gpasswd` requires synchronized fixture updates to avoid false failures.

**Study notes**
- Treat this as a contract snapshot, not executable logic.
- When failures occur, verify whether behavior changed intentionally vs. accidental UX drift.
- Cross-check paired test driver and invocation path in the same test directory to confirm when this output is expected (help path vs. invalid-argument path).

