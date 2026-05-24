# Research: sources/base-system/shadow/tests/usertools/05_userdel_del_from_group_members/data/gshadow

Source group: `group-007329-5dd120e7c760`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/05_userdel_del_from_group_members/data/group`

- **Purpose**: Baseline `/etc/group` fixture for a `userdel` test focused on cleaning group memberships.
- **Important symbols/config**:
  - Standard `name:x:GID:members` format.
  - `members` field is empty for all groups, including `Debian-exim:x:102:`.
  - Includes typical system groups (`root`, `daemon`, `nogroup`, etc.) and service group `Debian-exim`.
- **Dependencies**:
  - Must stay consistent with `passwd` primary GIDs and with `gshadow` group names/order.
- **Integration role**:
  - Input state for test harness before running `userdel`; verifies behavior when supplementary member lists are empty.
- **Risks**:
  - If a member list is accidentally added, test intent changes (would become a real member-removal case).
  - GID/name mismatch with other fixtures can cause unrelated failures.
- **Study notes**:
  - Key check after test: whether only intended group-related edits happen (likely none in member lists here).

### FILE: `sources/base-system/shadow/tests/usertools/05_userdel_del_from_group_members/data/gshadow`

- **Purpose**: Companion `/etc/gshadow` fixture for secure group metadata during `userdel` testing.
- **Important symbols/config**:
  - `name:passwd:admins:members` format.
  - Mostly `*` locked group passwords; `crontab` and `Debian-exim` use `x`.
  - `admins` and `members` fields are empty for all entries.
- **Dependencies**:
  - Must align 1:1 with `group` entries by group name.
- **Integration role**:
  - Ensures shadow tools exercise both public and shadow group databases when updating memberships.
- **Risks**:
  - Drift from `group` file can trigger parser/sync errors unrelated to `userdel` logic.
- **Study notes**:
  - In this dataset, expected `members` cleanup in `gshadow` is likely a no-op.

### FILE: `sources/base-system/shadow/tests/usertools/05_userdel_del_from_group_members/data/passwd`

- **Purpose**: Baseline `/etc/passwd` fixture providing users that may be targets of `userdel`.
- **Important symbols/config**:
  - `name:x:UID:GID:GECOS:home:shell` format.
  - Contains system/service users only; notable `Debian-exim:x:102:102::/var/spool/exim4:/bin/false`.
  - `nobody` and many low-UID service accounts present.
- **Dependencies**:
  - Primary GIDs should exist in `group`; usernames should exist in `shadow`.
- **Integration role**:
  - Source of account entry to delete; interacts with group cleanup logic in same test case.
- **Risks**:
  - If target user choice in test script differs from this fixture, assertions may silently test wrong behavior.
- **Study notes**:
  - Verify which username the test invokes with `userdel`; this file suggests a service-account deletion scenario.

### FILE: `sources/base-system/shadow/tests/usertools/05_userdel_del_from_group_members/data/shadow`

- **Purpose**: Baseline `/etc/shadow` fixture paired with `passwd` for authentication metadata.
- **Important symbols/config**:
  - `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - Most accounts locked (`*`), root has hash, `Debian-exim` uses `!` (disabled).
  - Aging fields are populated consistently.
- **Dependencies**:
  - Must contain same usernames as `passwd`.
- **Integration role**:
  - Lets `userdel` remove account credentials consistently while group-member cleanup is tested.
- **Risks**:
  - Username mismatch with `passwd` causes failures that mask group-membership behavior.
- **Study notes**:
  - Post-run validation should include removal of target shadow entry plus unchanged unrelated system entries.

