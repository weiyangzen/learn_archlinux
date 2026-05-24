# Research: sources/base-system/shadow/tests/grouptools/groupmod/07_groupmod_change_group_name_no_gshadow_group/config/etc/default/useradd

Source group: `group-006187-6da4c642a99e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/groupmod/07_groupmod_change_group_name_no_gshadow_group/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `groupmod` test scenario (`07_groupmod_change_group_name_no_gshadow_group`).  
It provides a deterministic `etc/default/useradd` config so account/group-related tools run with known defaults during the test setup.

### Important symbols / configuration
- `SHELL=/bin/foobar`: nonstandard shell path, useful for validating config parsing without relying on real shells.
- `GROUP=10`: default primary group when `useradd -n` is used.
- `HOME=/tmp`: default home base directory for created users.
- `INACTIVE=12`: disables account 12 days after password expiry.
- `EXPIRE=2007-12-02`: default account expiration date.
- Optional/commented knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation behavior)

### Dependencies
- Parsed by Shadow `useradd(8)` behavior (directly or via test harness invoking account creation tools).
- Interacts with `/etc/passwd`, `/etc/group`, and in this test family, behavior when `gshadow` is absent.

### Integration role
- Lives under test-local `config/etc/default/`, indicating an isolated filesystem fixture.
- Supports reproducible preconditions for group/account tool tests while focusing the case on group renaming without `gshadow`.

### Risks / edge considerations
- `EXPIRE` is a historical date; if account creation is exercised, resulting accounts may be immediately expired by design.
- Fake shell path may break login-shell validation in stricter environments, but is useful to catch assumptions.
- `GROUP=10` can be environment-sensitive if external host/group DB leaks into tests (should stay isolated).

### Study notes
- This file is not about production defaults; it is intentionally opinionated for test determinism.
- When analyzing failures in this test, check whether `useradd` defaults are being read from this fixture path versus host `/etc/default/useradd`.

