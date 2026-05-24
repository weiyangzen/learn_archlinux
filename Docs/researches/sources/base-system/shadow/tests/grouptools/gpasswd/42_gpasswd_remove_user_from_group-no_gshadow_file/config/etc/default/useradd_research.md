# Research: sources/base-system/shadow/tests/grouptools/gpasswd/42_gpasswd_remove_user_from_group-no_gshadow_file/config/etc/default/useradd

Source group: `group-005904-ba9d80a950ec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/42_gpasswd_remove_user_from_group-no_gshadow_file/config/etc/default/useradd`

### Purpose
Test fixture for Shadow’s `gpasswd` test scenario (`remove user from group` when `gshadow` is absent).  
This file seeds `/etc/default/useradd` with non-default values so test code can verify behavior under explicit account-creation defaults.

### Important symbols / configuration
- `SHELL=/bin/foobar`: sets a deliberately unusual default login shell to make default propagation detectable.
- `GROUP=10`: default primary group ID when `useradd -n` is used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: grace days after password expiry before account disable.
- `EXPIRE=2007-12-02`: default account expiration date.
- Commented knobs:
  - `SKEL` (skeleton files source)
  - `CREATE_MAIL_SPOOL` (mail spool creation toggle)

### Dependencies
- Parsed by Shadow `useradd(8)` logic via `/etc/default/useradd`.
- Indirectly affects test users/groups that may later be manipulated by `gpasswd`.
- Depends on test harness mounting this config into isolated test root (`config/etc/default/useradd` path suggests chroot/containerized fixture layout).

### Integration role
Provides deterministic account defaults during setup for the `gpasswd` regression/behavior test where `/etc/gshadow` is intentionally missing.  
Helps ensure observed outcomes come from `gpasswd`/group-file handling, not host defaults.

### Risks
- Historic/invalid defaults (`EXPIRE` in 2007, fake shell path) can break setup if tests expect account usability rather than metadata-only creation.
- `GROUP=10` is distro-dependent semantically; if test assumes meaning (“users”), numeric mapping may differ.
- If isolation fails, these defaults could contaminate host-side assumptions in non-hermetic runs.

### Study notes
- Confirm whether this fixture is consumed only during user creation pre-steps or validated directly in assertions.
- Check if tests intentionally rely on expired accounts (`EXPIRE`) to exercise edge behavior.
- Verify harness guarantees no fallback to host `/etc/default/useradd` when file missing/mis-mounted.

