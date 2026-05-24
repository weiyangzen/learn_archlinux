# Research: sources/base-system/shadow/tests/failures/usermod/09_usermod_change_user_name_open_gshadow_failure/config/etc/default/useradd

Source group: `group-005618-405343202b33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/usermod/09_usermod_change_user_name_open_gshadow_failure/config/etc/default/useradd`

### Purpose
Test fixture for `shadow` failure-case testing. It provides a controlled `/etc/default/useradd` so `usermod`/`useradd`-related behavior runs with deterministic defaults while validating a specific failure path (`open_gshadow_failure` during username change).

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally unusual shell path; useful to verify tooling does not depend on a normal shell default.
- `GROUP=10`: sets fallback primary group when `-n` is used.
- `HOME=/tmp`: default home base for new users.
- `INACTIVE=12`: password-expiry grace before account disable.
- `EXPIRE=2007-12-02`: fixed account expiry default (old/static date, likely intentional for deterministic tests).
- Commented options:
  - `SKEL` (skeleton dir)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Consumed by `useradd(8)` logic in shadow utilities.
- Indirectly influences `usermod` test setup if users/accounts are created under these defaults.
- Depends on parser behavior for `/etc/default/useradd` key-value format.

### Integration role in this test
- Sits under test-local `config/etc/default/useradd`, implying environment injection/chroot-style test harness rather than host config usage.
- Supports reproducibility of the `09_usermod_change_user_name_open_gshadow_failure` scenario by pinning baseline account defaults separate from host distro state.

### Risks / gotchas
- `SHELL=/bin/foobar` may trigger unrelated failures if code paths validate shell existence; can mask target failure if setup is too strict.
- Stale `EXPIRE` date could cause account-state side effects if test logic unexpectedly evaluates expiry.
- `GROUP=10` assumes group ID semantics in fixture environment; mismatch with test passwd/group data can create noisy failures.

### Study notes
- When reading this test, treat this file as **environment shaping**, not the core failure trigger.
- Correlate with:
  - fixture `passwd/group/gshadow` content,
  - harness mount/copy rules for `/etc/default/useradd`,
  - assertions confirming failure is specifically from `open_gshadow` path, not account-default side effects.

