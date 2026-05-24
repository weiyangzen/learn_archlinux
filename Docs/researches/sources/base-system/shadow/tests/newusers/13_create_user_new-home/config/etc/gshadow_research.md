# Research: sources/base-system/shadow/tests/newusers/13_create_user_new-home/config/etc/gshadow

Source group: `group-006647-240d9a84bcb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/newusers/13_create_user_new-home/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for the test environment before `newusers` runs.
- **Important symbols/config**:
  - Standard format: `group_name:x:GID:member_list`.
  - Mostly system groups with fixed low GIDs; includes `users` (GID 100), `crontab` (101), `Debian-exim` (102), `nogroup` (65534).
  - Member lists are empty for all entries.
- **Dependencies**:
  - GIDs must align with primary GIDs referenced in `/etc/passwd`.
  - Group names should match `/etc/gshadow`.
- **Integration role**: Provides canonical group namespace so `newusers` can assign/create user/group entries deterministically.
- **Risks**:
  - Any GID/name mismatch vs `passwd`/`gshadow` can cause failures or undefined behavior in account tools.
  - Debian-specific group set may reduce portability of expectations.
- **Study notes**: Confirm whether the test expects creation of a new private group or reuse of existing group IDs.

## FILE: `sources/base-system/shadow/tests/newusers/13_create_user_new-home/config/etc/gshadow`

- **Purpose**: Secure group metadata fixture paired with `/etc/group`.
- **Important symbols/config**:
  - Format: `group_name:password_field:admins:members`.
  - Most groups use `*` (no valid group password); `crontab` and `Debian-exim` use `x`.
  - Admin/member fields are empty for all groups.
- **Dependencies**:
  - One-to-one group name parity with `/etc/group` is required.
- **Integration role**: Ensures shadow-group state is present/parseable when `newusers` updates account databases.
- **Risks**:
  - Divergence from `/etc/group` can break consistency checks.
  - `*` vs `x` semantics may matter if test asserts exact file output.
- **Study notes**: Track whether `newusers` in this suite touches `gshadow` directly or only indirectly through group operations.

## FILE: `sources/base-system/shadow/tests/newusers/13_create_user_new-home/config/etc/passwd`

- **Purpose**: Baseline `/etc/passwd` user database fixture.
- **Important symbols/config**:
  - Format: `user:x:UID:GID:GECOS:home:shell`.
  - Contains root and system/service accounts only; no test target user pre-created.
  - `Debian-exim` has `/bin/false`; many service users have `/bin/sh`; `nobody` uses UID/GID 65534.
- **Dependencies**:
  - Primary GIDs must exist in `/etc/group`.
  - Usernames must align with `/etc/shadow` entries.
- **Integration role**: Starting user state against which `newusers` should append/modify records and create a new home directory.
- **Risks**:
  - UID/GID collisions with newly created test user can invalidate expectations.
  - Distro-specific defaults (homes/shells/service users) can make snapshots brittle across environments.
- **Study notes**: Validate expected post-test additions for UID/GID allocation and home path creation behavior.

## FILE: `sources/base-system/shadow/tests/newusers/13_create_user_new-home/config/etc/shadow`

- **Purpose**: Baseline password-aging/authentication shadow fixture.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - Most service users use `*` (locked), `Debian-exim` uses `!` (disabled), root has empty hash field.
  - Aging defaults commonly `0:99999:7` with historical `lastchg` values.
- **Dependencies**:
  - Username parity with `/etc/passwd` is required.
- **Integration role**: Defines pre-test auth state so `newusers` updates can be validated for password/shadow entry creation.
- **Risks**:
  - Root empty password field is insecure in real systems (acceptable only as controlled fixture).
  - Any missing/misaligned user entry vs `passwd` can cause tool errors.
- **Study notes**: Check whether this test asserts exact shadow aging fields for the newly created user or only entry existence.

