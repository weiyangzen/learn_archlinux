# Research: sources/base-system/shadow/tests/usertools/50_userdel_delete_users_group_no_gshadow_group/config/etc/default/useradd

Source group: `group-007508-fdd842ac6ae5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/50_userdel_delete_users_group_no_gshadow_group/config/etc/default/useradd`

### Purpose
Test fixture for `useradd(8)` defaults used in a Shadow test scenario (`50_userdel_delete_users_group_no_gshadow_group`).  
It deliberately sets explicit, unusual defaults so test behavior is deterministic and easy to detect.

### Important symbols / configuration
- `SHELL=/bin/foobar`: intentionally nonstandard shell value.
- `GROUP=10`: default group ID when relevant flags are used.
- `HOME=/tmp`: default base home directory.
- `INACTIVE=12`: inactivity lock period after password expiry.
- `EXPIRE=2007-12-02`: fixed account expiry date.
- `SKEL` and `CREATE_MAIL_SPOOL` are present as commented options (not active).

### Dependencies
- Consumed by Shadow `useradd` logic via `/etc/default/useradd`.
- Behavior depends on test environment account/group databases (`/etc/passwd`, `/etc/group`, and notably missing/altered `gshadow` state implied by test name).
- Relies on test harness mounting/copying this file into the fixture root at the expected path.

### Integration role
This file helps shape account/group creation defaults before `userdel` behavior is exercised.  
In this test family, it likely ensures user/group lifecycle operations run under controlled defaults while validating deletion behavior when group metadata (`gshadow`) is absent.

### Risks / edge cases
- `SHELL=/bin/foobar` may not exist; if a test unexpectedly validates shell existence, outcomes may vary.
- `EXPIRE=2007-12-02` is always in the past on modern runs, which can force expired-account semantics.
- `HOME=/tmp` can collide with existing paths or cleanup assumptions.
- `GROUP=10` is distro-dependent; if GID 10 maps differently, behavior may diverge outside isolated fixtures.

### Study notes
- The comments document intended `useradd` semantics (`-n`, `-g`, per-user primary group behavior), making this useful for understanding default-group resolution paths.
- For debugging related failures, compare effective defaults read by `useradd` versus expected fixture values first.
- Pay attention to whether this test is validating *parsing of defaults* vs *user/group deletion side effects*; this file influences setup more than deletion logic directly.

