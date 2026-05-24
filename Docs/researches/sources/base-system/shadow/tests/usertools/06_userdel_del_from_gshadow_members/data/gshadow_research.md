# Research: sources/base-system/shadow/tests/usertools/06_userdel_del_from_gshadow_members/data/gshadow

Source group: `group-007333-73e97341a73d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/06_userdel_del_from_gshadow_members/data/group`
- **Purpose**: Test fixture for `/etc/group` input in a `userdel` behavior test.
- **Important symbols/configuration**:
  - Standard Debian-like system groups with GIDs.
  - `users:x:100:root` is the key explicit member mapping in this file.
  - `crontab` and `Debian-exim` groups are present as non-core service groups.
- **Dependencies**:
  - Must be interpreted together with companion `gshadow`, `passwd`, and `shadow` fixture files.
  - Consumed by shadow-utils test harness for group membership updates.
- **Integration role**:
  - Provides canonical group membership source (`group` file view) for validating post-`userdel` side effects.
- **Risks / edge cases**:
  - Membership consistency risk: this file has `users` membership (`root`) that is not mirrored in `gshadow`.
  - Tests can become brittle if parser behavior differs when `group` and `gshadow` disagree.
- **Study notes**:
  - Focus on how the test expects reconciliation between `group` member lists and `gshadow` member lists after deletion operations.

### FILE: `sources/base-system/shadow/tests/usertools/06_userdel_del_from_gshadow_members/data/gshadow`
- **Purpose**: Test fixture for `/etc/gshadow` secure group metadata.
- **Important symbols/configuration**:
  - Format is `group:passwd:admins:members`.
  - Most entries are `*` (non-usable group password); `crontab` and `Debian-exim` use `x`.
  - Member/admin lists are empty for all groups in this snapshot.
- **Dependencies**:
  - Group names should align with `group` file entries.
  - Shadow-utils `userdel` path that edits supplementary memberships depends on this structure.
- **Integration role**:
  - Acts as authoritative secure membership/admin store for group maintenance logic.
- **Risks / edge cases**:
  - Empty member lists everywhere can hide whether deletion logic actually removes names vs no-op.
  - Divergence from `group` membership (`users` group) is a notable consistency hazard and likely test-relevant.
- **Study notes**:
  - Verify whether test assertions check only `gshadow`, or both `group` and `gshadow`, when removing a user.

### FILE: `sources/base-system/shadow/tests/usertools/06_userdel_del_from_gshadow_members/data/passwd`
- **Purpose**: Fixture `/etc/passwd` account database for the same test scenario.
- **Important symbols/configuration**:
  - Contains only system/service users plus `root`, `nobody`, `Debian-exim`.
  - Shells vary (`/bin/sh`, `/bin/false`, `/bin/bash`), reflecting service-account defaults.
  - No obvious regular non-system user entry in this snapshot.
- **Dependencies**:
  - Must align with `shadow` usernames for account validity.
  - `userdel` target resolution depends on entries here.
- **Integration role**:
  - Provides identity and UID/GID mapping context used when deleting users and updating group memberships.
- **Risks / edge cases**:
  - If test expects deletion of a user not present here, setup must create that user elsewhere; otherwise behavior is undefined/no-op.
  - Sparse account set may miss multi-user membership interactions.
- **Study notes**:
  - Compare target user in test driver (not shown) against this baseline to understand whether the test mutates fixture state before invoking `userdel`.

### FILE: `sources/base-system/shadow/tests/usertools/06_userdel_del_from_gshadow_members/data/shadow`
- **Purpose**: Fixture `/etc/shadow` credential/aging database paired with `passwd`.
- **Important symbols/configuration**:
  - Usernames match `passwd` entries.
  - Mix of `*`, `!`, and hashed password formats (`root` has hash; `Debian-exim` locked with `!`).
  - Aging fields use common defaults (`0:99999:7`).
- **Dependencies**:
  - One-to-one alignment with `passwd` is required for valid account operations.
  - Used by shadow-utils code paths even when test focus is group membership cleanup.
- **Integration role**:
  - Ensures account database is complete/realistic so `userdel` runs in a valid NSS/shadow context.
- **Risks / edge cases**:
  - If account removal is part of the test, both `passwd` and `shadow` must remain synchronized after operation.
  - Locked/service accounts can mask differences between deletion eligibility and membership cleanup logic.
- **Study notes**:
  - Main relevance is structural integrity with `passwd`; direct gshadow-member deletion behavior is likely indirect from this file.

