# Research: sources/base-system/shadow/tests/usertools/07_userdel_del_from_gshadow_admins/data/gshadow

Source group: `group-007337-e0c62f28d1b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/07_userdel_del_from_gshadow_admins/data/group`

- **Purpose**: Primary group database fixture for a `shadow` usertools test case; defines group names, GIDs, and `/etc/group` member lists before/after `userdel` behavior is validated.
- **Important symbols/config**:
  - Format: `group_name:x:GID:member1,member2`.
  - `users:x:100:root` is the only explicit member list with `root`.
  - System-style groups and Debian-specific service groups (`crontab`, `Debian-exim`) are present.
- **Dependencies**:
  - Must stay name/GID-aligned with `passwd` primary GIDs and with group names in `gshadow`.
- **Integration role**:
  - Acts with `gshadow` as the group metadata source used by test harness when invoking `userdel`.
- **Risks**:
  - Any mismatch vs `gshadow` or `passwd` can cause test failures unrelated to the intended admin-removal logic.
  - Sparse member lists may hide corner cases unless paired with targeted `gshadow` admin/member entries.
- **Study notes**:
  - Check whether the tested username is expected in group member fields here or only in `gshadow` admin/member fields.

### FILE: `sources/base-system/shadow/tests/usertools/07_userdel_del_from_gshadow_admins/data/gshadow`

- **Purpose**: Secure group database fixture (`/etc/gshadow`) used to verify `userdel` effects on group admins/members.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Most entries are `*::` (no admins, no members).
  - `users:*::root` places `root` in **members** field, not admins.
  - `crontab:x::` and `Debian-exim:x::` use `x` in password field.
- **Dependencies**:
  - Group names must correspond exactly to `/etc/group`.
  - Usernames referenced here (e.g., `root`) must exist in `passwd`.
- **Integration role**:
  - Core file for this test family (`del_from_gshadow_admins`), since admin/member cleanup logic is driven by `gshadow` fields.
- **Risks**:
  - If target user is absent from admins field, test may validate no-op or wrong path unless other fixtures/expected outputs define the real condition.
  - Inconsistent handling of `*` vs `x` password placeholders can introduce parser-compatibility edge cases.
- **Study notes**:
  - Focus on differences between admins (3rd field) and members (4th field); this fixture currently exercises member presence more visibly than admin presence.

### FILE: `sources/base-system/shadow/tests/usertools/07_userdel_del_from_gshadow_admins/data/passwd`

- **Purpose**: Account database fixture (`/etc/passwd`) supplying valid users for `userdel` test execution.
- **Important symbols/config**:
  - Format: `user:x:UID:GID:gecos:home:shell`.
  - Contains `root` and standard system/service users; no extra regular users beyond defaults.
  - Primary GIDs map to groups defined in `group` (e.g., `games` -> GID 60).
- **Dependencies**:
  - Username set must align with `shadow` entries.
  - GIDs should align with `/etc/group`.
- **Integration role**:
  - Provides the candidate identities that `userdel` can target and that `gshadow` references.
- **Risks**:
  - Missing user referenced in `gshadow` would cause inconsistent cleanup semantics.
  - Minimal user population may limit coverage of multi-group/admin relationships.
- **Study notes**:
  - Verify which specific account this test deletes in surrounding harness logic; this file alone does not encode test action.

### FILE: `sources/base-system/shadow/tests/usertools/07_userdel_del_from_gshadow_admins/data/shadow`

- **Purpose**: Secure password database fixture (`/etc/shadow`) paired with `passwd` to make account set complete/parsable for user management tools.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - Most system users are locked (`*`), `Debian-exim` has `!`, `root` has a hash.
- **Dependencies**:
  - Usernames must match `passwd` one-to-one.
- **Integration role**:
  - Ensures `userdel` can operate against realistic account metadata without shadow lookup errors.
- **Risks**:
  - Username mismatch with `passwd` would break test setup.
  - Password-state differences (`*` vs `!` vs hash) can affect edge behavior if test unexpectedly touches auth-policy code paths.
- **Study notes**:
  - This file appears supportive rather than focal for `gshadow` admin deletion; main assertions likely target group databases.

