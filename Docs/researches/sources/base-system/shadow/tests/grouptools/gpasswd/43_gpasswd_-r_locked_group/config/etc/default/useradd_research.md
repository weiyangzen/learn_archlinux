# Research: sources/base-system/shadow/tests/grouptools/gpasswd/43_gpasswd_-r_locked_group/config/etc/default/useradd

Source group: `group-005908-7fb96e549f5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/43_gpasswd_-r_locked_group/config/etc/default/useradd`

**Purpose**
- Test fixture for `/etc/default/useradd` used in the `shadow` test scenario `43_gpasswd_-r_locked_group`.
- Provides deterministic `useradd` defaults during test execution, instead of relying on host system defaults.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: nonstandard default login shell (likely intentional to make default usage visible in tests).
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base directory.
- `INACTIVE=12`: days after password expiry before disabling account.
- `EXPIRE=2007-12-02`: fixed default account expiry date.
- Commented but documented options:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

**Dependencies**
- Parsed by `useradd(8)` behavior in the `shadow` suite.
- Depends on test harness mounting/providing this file at `etc/default/useradd` within the test root.

**Integration role**
- Part of test environment configuration under a specific `gpasswd` test case directory.
- Helps ensure account-creation side effects and defaults are controlled if user creation occurs as part of setup or related flows.

**Risks / edge cases**
- Very old `EXPIRE` date can immediately produce expired/disabled-account behavior if used directly.
- Fake shell path (`/bin/foobar`) can break login/shell validation if test unexpectedly requires a real shell.
- `HOME=/tmp` can create collisions or permission side effects in shared test environments.
- If tests implicitly assume distro defaults, this fixture can mask compatibility issues.

**Study notes**
- This file is configuration-only (no executable logic), but it can strongly influence `useradd`-driven setup state.
- When debugging failures in this test area, verify whether `useradd` is invoked and whether these defaults are being applied versus overridden by flags (`-g`, `-d`, `-s`, etc.).

