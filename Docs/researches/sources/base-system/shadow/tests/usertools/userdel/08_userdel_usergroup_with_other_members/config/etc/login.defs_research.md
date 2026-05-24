# Research: sources/base-system/shadow/tests/usertools/userdel/08_userdel_usergroup_with_other_members/config/etc/login.defs

Source group: `group-008006-751d64bc4148`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/userdel/08_userdel_usergroup_with_other_members/config/etc/group`
- **Purpose:** Seed `/etc/group` state for a `userdel` test where target user’s private group exists but has another member.
- **Important symbols/configuration:** `foo:x:1000:foo2` is the key line; group `foo` (GID 1000) includes supplementary member `foo2`. Also `users:x:100:foo` makes `foo` a supplementary member elsewhere.
- **Dependencies:** Must align with `/etc/passwd` UIDs/GIDs and `/etc/gshadow` group membership.
- **Integration role:** Drives whether `userdel` removes only user `foo` or also the `foo` group under `USERGROUPS_ENAB`.
- **Risks:** If `foo2` is removed from this file but not `gshadow`, test semantics change or become inconsistent.
- **Study notes:** This fixture is designed to validate that a user-private group is **not** deleted when other members still belong to it.

### `sources/base-system/shadow/tests/usertools/userdel/08_userdel_usergroup_with_other_members/config/etc/gshadow`
- **Purpose:** Shadow-group companion to `/etc/group` for the same scenario.
- **Important symbols/configuration:** `foo:*::foo2` mirrors the `foo` group’s remaining member (`foo2`); no admins listed.
- **Dependencies:** Must stay synchronized with `/etc/group` for group names and membership.
- **Integration role:** `userdel` implementations that update secure group state must reconcile both files.
- **Risks:** Membership divergence between `group` and `gshadow` can cause false positives/negatives in tests.
- **Study notes:** Presence of `foo2` here is critical evidence that group `foo` is non-empty.

### `sources/base-system/shadow/tests/usertools/userdel/08_userdel_usergroup_with_other_members/config/etc/login.defs`
- **Purpose:** Global behavior controls for shadow tools in this fixture.
- **Important symbols/configuration:** `USERGROUPS_ENAB yes` is the central toggle; it allows useradd/userdel private-group behavior, including auto-removal of empty user groups.
- **Dependencies:** Consumed by shadow utilities (`useradd`, `userdel`, `usermod`) together with passwd/group databases.
- **Integration role:** Provides the policy context under which group-removal decisions are made.
- **Risks:** If changed to `no`, this test’s intent becomes invalid because user-group deletion policy changes.
- **Study notes:** Most other settings are baseline Debian-style defaults and not specific to this test objective.

### `sources/base-system/shadow/tests/usertools/userdel/08_userdel_usergroup_with_other_members/config/etc/passwd`
- **Purpose:** User account inventory for the deletion scenario.
- **Important symbols/configuration:** `foo:x:1000:1000:::/bin/false` (target user) and `foo2:x:1001:1001:::/bin/false` (other user who remains). `foo`’s primary GID is its usergroup `1000`.
- **Dependencies:** GIDs must exist in `/etc/group`; corresponding password state lives in `/etc/shadow`.
- **Integration role:** `userdel foo` should remove `foo` from here while leaving `foo2` intact.
- **Risks:** If `foo`’s primary GID no longer matches group `foo`, test no longer represents user-private-group behavior.
- **Study notes:** Both users are non-login (`/bin/false`), emphasizing account metadata behavior rather than session/auth behavior.

### `sources/base-system/shadow/tests/usertools/userdel/08_userdel_usergroup_with_other_members/config/etc/shadow`
- **Purpose:** Password-aging and lock state for accounts in the fixture.
- **Important symbols/configuration:** `foo:!:` and `foo2:!:` indicate locked passwords; standard aging fields are populated.
- **Dependencies:** One-to-one account name alignment with `/etc/passwd`.
- **Integration role:** Ensures `userdel` removes `foo`’s secure credential entry along with passwd entry.
- **Risks:** Missing or mismatched entries can shift failure mode from group-policy logic to account-database consistency errors.
- **Study notes:** Locked-password setup keeps focus on deletion bookkeeping, not authentication outcomes.

