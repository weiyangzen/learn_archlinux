# Research: sources/base-system/shadow/tests/usertools/userdel/01_userdel_usage/config/etc/default/useradd

Source group: `group-007979-a640c17a7159`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/01_userdel_usage/config/etc/default/useradd`

**Purpose**
- Test fixture for Shadow’s `usertools/userdel` usage test case.
- Provides a synthetic `/etc/default/useradd` so tests can control baseline account defaults independently of host system settings.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard shell path, likely intentional to verify tooling reads configured defaults rather than assuming `/bin/sh` or `/bin/bash`.
- `GROUP=10`: default primary group when `useradd -n` behavior is involved.
- `HOME=/tmp`: default home base directory for created users.
- `INACTIVE=12`: account disable delay after password expiry.
- `EXPIRE=2007-12-02`: explicit default account expiration date (historical date, useful for deterministic edge behavior).
- Commented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Parsed by Shadow user-management utilities that honor `/etc/default/useradd` (primarily `useradd`; indirectly relevant for user lifecycle tests that may create/delete users).
- Depends on test harness mounting/pointing utilities to this config path instead of real system config.

**Integration role**
- Acts as controlled config input within `01_userdel_usage`.
- Supports reproducible behavior in usage/argument-path tests by fixing defaults that could otherwise vary by distro/environment.

**Risks / gotchas**
- `EXPIRE` is in the past; if a test unexpectedly creates users with defaults applied, they may be immediately expired/disabled, which can mask unrelated failures.
- Fake shell (`/bin/foobar`) can trigger failures if tests invoke login/shell-dependent flows.
- `HOME=/tmp` can cause collisions/cleanup issues in parallel or repeated runs if isolation is weak.

**Study notes**
- For debugging this test family, confirm whether `userdel` scenario first creates users via `useradd` and therefore inherits these defaults.
- Compare with neighboring test fixtures to identify which defaults are intentionally varied per case.
- If behavior differs across environments, verify config resolution order (`/etc/default/useradd` vs command-line overrides).

