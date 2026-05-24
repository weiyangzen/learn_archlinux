# Research: sources/base-system/shadow/tests/usertools/51_userdel_delete_users_group_no_gshadow_file/config/etc/default/useradd

Source group: `group-007512-fd184546861c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [config/etc/default/useradd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/51_userdel_delete_users_group_no_gshadow_file/config/etc/default/useradd)

**Purpose**
Defines a test-specific `useradd` defaults file used by the Shadow test scenario `51_userdel_delete_users_group_no_gshadow_file`. It forces predictable account-creation defaults so the test can exercise `userdel` behavior under controlled inputs.

**Important symbols / configuration**
- `SHELL=/bin/foobar`: intentionally unusual shell path to verify config consumption and avoid relying on host defaults.
- `GROUP=10`: default group id when `useradd -n` behavior applies.
- `HOME=/tmp`: default home base for created users.
- `INACTIVE=12`: grace period after password expiry before disable.
- `EXPIRE=2007-12-02`: fixed account expiry date (historical/static for fixture determinism).
- Commented knobs: `SKEL`, `CREATE_MAIL_SPOOL` show optional defaults not enabled in this fixture.

**Dependencies**
- Parsed by `useradd(8)` from Shadow utilities.
- Consumed by the surrounding test harness under `tests/usertools/...`.
- Indirectly affects later `userdel` assertions by shaping how test users/groups are initially created.

**Integration role**
This file is fixture input, not production policy. It helps make the test reproducible by pinning default account attributes instead of inheriting environment/system defaults.

**Risks / edge cases**
- `EXPIRE` is long in the past; if test logic depends on active accounts, this can change behavior.
- `SHELL=/bin/foobar` may be nonexistent; suitable for parser/default tests, risky if test expects valid login shell semantics.
- `HOME=/tmp` can collide with host/tmp handling if isolation is weak.
- `GROUP=10` assumes a stable GID mapping in test environment.

**Study notes**
- Read alongside test setup/expected-output files to confirm which fields are asserted vs incidental.
- Check whether test intentionally validates missing `gshadow` handling only, or also useradd-default propagation side effects.


