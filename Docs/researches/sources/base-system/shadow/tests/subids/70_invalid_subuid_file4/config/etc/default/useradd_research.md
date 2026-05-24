# Research: sources/base-system/shadow/tests/subids/70_invalid_subuid_file4/config/etc/default/useradd

Source group: `group-007256-6d288e167ab8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/70_invalid_subuid_file4/config/etc/default/useradd`

**Purpose**
- Test fixture for `shadow` test suite (`subids`, case `70_invalid_subuid_file4`).
- Provides a synthetic `/etc/default/useradd` with unusual/legacy values to exercise account-creation behavior under a broader invalid-subuid scenario.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally nonstandard shell path.
- `GROUP=10`: fixed default primary group when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: hardcoded default account expiry date in the past.
- Commented options (`SKEL`, `CREATE_MAIL_SPOOL`) document optional defaults but are inactive.

**Dependencies**
- Consumed by `useradd(8)` logic during test execution.
- Depends on test harness mounting/using this file as `/etc/default/useradd` in the test environment.
- Semantics tied to `shadow` parsing of key-value defaults and date handling.

**Integration role**
- Part of test input configuration, not production runtime config.
- Helps isolate behavior when account defaults are extreme/invalid while subid-related validation is tested in the same case folder.

**Risks / edge cases**
- Past `EXPIRE` date can force immediate expiry behavior and may mask other failure causes if assertions are broad.
- Invalid shell path (`/bin/foobar`) can trigger login/shell-related failures unrelated to subid parsing.
- `HOME=/tmp` may interact with filesystem permissions or cleanup-sensitive tests.
- `GROUP=10` assumes group ID presence/meaning in the fixture environment.

**Study notes**
- In analysis, separate effects from:
  1. subuid/subgid file invalidity (primary test theme), and
  2. `useradd` default-policy side effects from this fixture.
- Verify whether test assertions target parsing/exit codes vs. created account metadata, since these defaults can influence both.

