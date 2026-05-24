# Research: sources/base-system/shadow/tests/failures/userdel/03_userdel_shadow_rename_failure/config/etc/login.defs

Source group: `group-005532-f0db1e14b36f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/userdel/03_userdel_shadow_rename_failure/config/etc/group`
- **Purpose**: Group database fixture for the `userdel` failure scenario; provides baseline supplementary/primary group state before deletion.
- **Important symbols/config**:
  - `foo:x:1000:foo` defines group `foo` (GID 1000) with member `foo`.
  - Standard system groups are present to resemble a realistic distro environment.
- **Dependencies**:
  - Must stay consistent with `passwd` (`foo` has primary GID 1000).
  - Paired with `gshadow` for secure group metadata.
- **Integration role**:
  - `userdel` and related shadow utilities read this while updating/removing user/group entries.
- **Risks / study notes**:
  - Inconsistency between `group` and `gshadow` can change failure mode.
  - Presence of user-private group `foo` likely interacts with `USERGROUPS_ENAB yes` in `login.defs`.

### `sources/base-system/shadow/tests/failures/userdel/03_userdel_shadow_rename_failure/config/etc/gshadow`
- **Purpose**: Secure group-shadow fixture matching `group` for the same test case.
- **Important symbols/config**:
  - `foo:*::foo` mirrors `group`’s `foo` membership.
  - Most system groups use `*` (locked/no direct group password); `crontab` and `Debian-exim` use `x`.
- **Dependencies**:
  - One-to-one group-name alignment with `/etc/group` is required.
- **Integration role**:
  - Updated alongside `/etc/group`; rename/write path failures in this test family may involve this pair.
- **Risks / study notes**:
  - If `foo` membership diverges from `/etc/group`, observed behavior may test mismatch handling instead of rename failure handling.

### `sources/base-system/shadow/tests/failures/userdel/03_userdel_shadow_rename_failure/config/etc/login.defs`
- **Purpose**: Policy/config fixture controlling `userdel` behavior and related account-management defaults.
- **Important symbols/config**:
  - `USERGROUPS_ENAB yes`: enables deletion of user-private groups when empty.
  - `MAIL_DIR /var/mail`: affects mailbox cleanup path for user removal flows.
  - `UID_MIN 1000`, `GID_MIN 100`: places `foo` in normal-user ranges.
- **Dependencies**:
  - Consumed by shadow utilities (`useradd/usermod/userdel`).
- **Integration role**:
  - Determines whether deleting `foo` should also attempt deleting group `foo`, which increases write operations across account DB files.
- **Risks / study notes**:
  - This file is large and mostly unrelated to this scenario; only a few keys materially affect `userdel`.
  - Drift in `USERGROUPS_ENAB` can alter expected file-update set and failure surface.

### `sources/base-system/shadow/tests/failures/userdel/03_userdel_shadow_rename_failure/config/etc/passwd`
- **Purpose**: Main account database fixture including target user `foo`.
- **Important symbols/config**:
  - `foo:x:1000:1000::/home/foo:/bin/false` is the deletion target.
  - `foo` primary GID links to group `foo` in `/etc/group`.
- **Dependencies**:
  - Username must match entries in `/etc/shadow`; primary GID must match `/etc/group`.
- **Integration role**:
  - `userdel` removes/rewrites this file; rename failure tests commonly assert transactional/error behavior after failed write/rename steps.
- **Risks / study notes**:
  - Missing/inconsistent `foo` across related files would invalidate the scenario.
  - `/bin/false` shell indicates non-login test account, reducing unrelated login-side effects.

### `sources/base-system/shadow/tests/failures/userdel/03_userdel_shadow_rename_failure/config/etc/shadow`
- **Purpose**: Secure password-aging fixture corresponding to `/etc/passwd`.
- **Important symbols/config**:
  - `foo:!:12977:0:99999:7:::` (locked password) for test user.
  - Standard aging fields are populated uniformly.
- **Dependencies**:
  - Entry names must align with `/etc/passwd`.
- **Integration role**:
  - `userdel` must remove `foo` from both passwd/shadow sets; rename/write failure handling may require rollback or partial-state checks.
- **Risks / study notes**:
  - Partial updates between `passwd` and `shadow` are a key integrity risk this test family is likely guarding against.
  - Root hash is fixture data; avoid treating it as live secret context.

