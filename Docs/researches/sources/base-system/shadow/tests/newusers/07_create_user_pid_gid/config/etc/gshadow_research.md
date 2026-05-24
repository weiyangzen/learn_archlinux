# Research: sources/base-system/shadow/tests/newusers/07_create_user_pid_gid/config/etc/gshadow

Source group: `group-006623-0532720d35aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/07_create_user_pid_gid/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for a `newusers` test case focused on creating users/groups with explicit IDs.
- **Important symbols/configuration**: Standard `name:x:GID:members` format; includes many low/system GIDs (`0..102`) and `nogroup:65534`. Notable preexisting groups include `users:100`, `crontab:101`, `Debian-exim:102`.
- **Dependencies**: Must stay consistent with `gshadow` (same group names) and with `passwd` primary GIDs for existing users.
- **Integration role**: Defines pre-test group namespace so `newusers` behavior can be validated against occupied and free GID ranges.
- **Risks**: Any mismatch with `gshadow` or user primary groups can cause test failures unrelated to target logic; duplicate/changed GIDs can alter expected outcomes.
- **Study notes**: This fixture represents a Debian-like legacy baseline, useful for checking deterministic ID allocation and collision handling.

## FILE: `sources/base-system/shadow/tests/newusers/07_create_user_pid_gid/config/etc/gshadow`

- **Purpose**: Secure group database companion fixture for `/etc/group` in the same test scenario.
- **Important symbols/configuration**: `group:password:admins:members` format; mostly `*` (locked/no usable group password). `crontab` and `Debian-exim` use `x` placeholder.
- **Dependencies**: One-to-one group name alignment with `/etc/group` is required.
- **Integration role**: Ensures the test environment is structurally valid for tools that require both group files, not just `/etc/group`.
- **Risks**: Divergence from `/etc/group` (missing/extra names) can break account-management operations before `newusers` logic is exercised.
- **Study notes**: Password/admin/member fields are intentionally empty, indicating this test centers on ID/state setup, not group membership administration.

## FILE: `sources/base-system/shadow/tests/newusers/07_create_user_pid_gid/config/etc/passwd`

- **Purpose**: Baseline `/etc/passwd` fixture listing existing system/service users before test execution.
- **Important symbols/configuration**: `name:x:UID:GID:gecos:home:shell`; includes root and common service accounts; key high UID/GID edge `nobody:65534:65534`; `Debian-exim` present with `/bin/false`.
- **Dependencies**: Primary GIDs must exist in `/etc/group`; user names should match entries in `/etc/shadow`.
- **Integration role**: Establishes occupied UID/GID space and existing account map against which `newusers` create/update behavior is validated.
- **Risks**: If UID/GID mappings drift from group/shadow fixtures, failures may reflect fixture inconsistency instead of `newusers` behavior.
- **Study notes**: Mix of interactive and non-login shells helps emulate realistic system state and can expose policy/path handling differences.

## FILE: `sources/base-system/shadow/tests/newusers/07_create_user_pid_gid/config/etc/shadow`

- **Purpose**: Baseline `/etc/shadow` fixture for password-aging/auth state corresponding to `passwd` users.
- **Important symbols/configuration**: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; service users mostly `*` (locked), `Debian-exim` uses `!` (explicitly disabled), root has empty hash here.
- **Dependencies**: Username parity with `/etc/passwd` is required; field semantics depend on shadow-utils parsing.
- **Integration role**: Provides complete account database context so `newusers` can run in a realistic auth metadata environment.
- **Risks**: Username mismatch with `/etc/passwd` can invalidate the fixture; unusual hash states (empty root hash) may affect assumptions if tests touch authentication paths.
- **Study notes**: Aging values are mostly uniform (`min=0 max=99999 warn=7`), suggesting auth aging is not the variable under test; ID creation/collision behavior likely is.

