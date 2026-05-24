# Research: sources/base-system/shadow/tests/split_groups/02_useradd_no_split_group/config/etc/default/useradd

Source group: `group-006911-749f3d18beb1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/split_groups/02_useradd_no_split_group/config/etc/default/useradd`

### Purpose
Fixture config for `useradd(8)` in a shadow test case (`02_useradd_no_split_group`). It defines baseline defaults that `useradd` reads when creating accounts, so the test can validate behavior under controlled defaults (especially primary-group behavior).

### Important symbols / configuration
- `SHELL=/bin/sh`: default login shell for new users.
- `GROUP=100`: default group ID used when `-n` is specified (instead of creating a per-user primary group).
- `HOME=/home`: base home directory path.
- `INACTIVE=-1`: disable account inactivity lockout after password expiry (effectively “never auto-disable”).
- `EXPIRE=`: no default account expiry date.
- `SKEL=/etc/skel`: skeleton files source for new home directories.
- `CREATE_MAIL_SPOOL=no`: do not create mail spool by default.

### Dependencies
- Consumed by `useradd` implementation from shadow utilities.
- Semantics depend on command-line flags (`-n`, `-g`, etc.) in the invoking test.
- Relies on expected presence of filesystem paths (`/home`, `/etc/skel`) in test environment or mock root.

### Integration role in this test area
- Acts as deterministic input for split-groups test coverage.
- `GROUP=100` is likely central to verifying behavior when user-private-group creation is bypassed (`-n`) versus default behavior (create same-name primary group).
- Supports reproducible account-creation defaults independent of host distro defaults.

### Risks / gotchas
- If test harness unintentionally uses host `/etc/default/useradd` instead of this fixture, results can drift.
- `GROUP=100` is distro-conventional but not universal; assumptions around GID ownership may fail in non-Debian-like environments.
- `CREATE_MAIL_SPOOL=no` and `SKEL` path assumptions can hide or trigger side effects depending on filesystem setup.

### Study notes
- In follow-up files, confirm exactly how `useradd` is invoked (`-n`/`-g`) to map expected group outcomes.
- Check whether tests chroot or override config lookup path; that determines fixture isolation quality.
- Compare with sibling split-group test configs to see what variables are intentionally varied for coverage.

