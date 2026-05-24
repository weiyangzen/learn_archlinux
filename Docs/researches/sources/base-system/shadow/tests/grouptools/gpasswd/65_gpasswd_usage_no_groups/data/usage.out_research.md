# Research: sources/base-system/shadow/tests/grouptools/gpasswd/65_gpasswd_usage_no_groups/data/usage.out

Source group: `group-005992-0a80ebb8c4b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/65_gpasswd_usage_no_groups/data/usage.out`

**Purpose**
- Captures the expected `gpasswd` help/usage text for a negative/usage-path test (`.../65_gpasswd_usage_no_groups`), likely validating behavior when invoked without required `GROUP` argument.

**Important symbols / configuration surfaced**
- Command shape: `gpasswd [option] GROUP`.
- Supported options listed in output:
  - `-a/--add USER`
  - `-d/--delete USER`
  - `-h/--help`
  - `-Q/--root CHROOT_DIR`
  - `-r/--remove-password`
  - `-R/--restrict`
  - `-M/--members USER,...`
  - `-A/--administrators ADMIN,...`
- Constraint text is explicit: options cannot be combined except `-A` and `-M`.

**Dependencies**
- Depends on the runtime `gpasswd` binary’s exact help formatting and wording.
- Depends on test harness comparison logic (likely exact or near-exact text match against this fixture).

**Integration role in test suite**
- Acts as a golden output fixture for CLI usage validation in the `shadow` grouptools test tree.
- Helps detect regressions in argument parsing UX, option availability, and documented combination rules.

**Risks / fragility**
- High brittleness to cosmetic upstream changes (spacing, wrapping, capitalization, punctuation).
- Locale-sensitive environments could break expectations if tests are not pinned to a fixed locale.
- Option-set drift across versions may cause false failures if fixture is not updated with binary behavior.

**Study notes**
- Treat as contract-style user-facing CLI spec snapshot rather than executable logic.
- When debugging failing tests here, compare:
  1. actual `gpasswd --help` output under test environment,
  2. locale settings,
  3. shadow version/patch level affecting option list or phrasing.

