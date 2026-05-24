# Research: sources/base-system/shadow/tests/grouptools/gpasswd/30_gpasswd_lock_password-no_gshadow_file/config/etc/default/useradd

Source group: `group-005856-cb1e54212b21`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/30_gpasswd_lock_password-no_gshadow_file/config/etc/default/useradd`

### Purpose
Test fixture for `/etc/default/useradd` used in a `shadow` test scenario (`gpasswd_lock_password-no_gshadow_file`).  
It provides explicit non-default values so account-creation behavior can be made deterministic during test execution.

### Important symbols / configuration
- `SHELL=/bin/foobar`: default login shell for new users.
- `GROUP=10`: default primary group only when `useradd -n` is used.
- `HOME=/tmp`: base/default home directory.
- `INACTIVE=12`: days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- Optional knobs are present but commented out:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL`

### Dependencies
- Consumed by `useradd(8)`/shadow user-management tooling when this config path is active.
- Test correctness depends on this file being picked up in the test environment’s `/etc/default/useradd` location.

### Integration role
- Part of the test config tree for a `gpasswd`/grouptools case.
- Establishes controlled account defaults that may influence setup users/groups created during the test, even though the top-level case is about `gpasswd` behavior without a `gshadow` file.

### Risks / gotchas
- `SHELL=/bin/foobar` is likely nonexistent on real systems; fine for fixture isolation but unsafe if leaked into a real environment.
- `EXPIRE=2007-12-02` is long expired; can cause immediate-expiry behavior if interpreted literally.
- `HOME=/tmp` may create unusual permissions/cleanup side effects.
- `GROUP=10` is distro-dependent semantics; group ID meaning may vary.

### Study notes
- Comments document nuanced `useradd` behavior: `GROUP` only applies with `-n`; default otherwise is user-private-group creation.
- This fixture appears intentionally “hostile/nonstandard” to stress parser/behavior paths rather than model production defaults.

