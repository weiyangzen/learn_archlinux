# Research: sources/base-system/shadow/tests/usertools/05_userdel_del_from_group_members/config/etc/gshadow

Source group: `group-007327-a4041eaa3652`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/05_userdel_del_from_group_members/config/etc/group`
- **Purpose**: Seed `/etc/group` state for a `userdel` test focused on removing a user from supplementary group member lists.
- **Important symbols/config**:
  - `users:x:100:foo` is the key fixture: user `foo` appears as a supplementary member of `users`.
  - `foo:x:1000:` defines `foo`’s primary group (GID 1000).
  - Standard system groups are present to look like a realistic baseline and reduce accidental edge behavior.
- **Dependencies**: Must align with `passwd` (`foo` user, primary GID 1000) and typically with `gshadow` for group metadata parity.
- **Integration role**: Main assertion surface for test name `05_userdel_del_from_group_members`; expected mutation is likely removal of `foo` from `users` member list after deletion.
- **Risks**:
  - Group/gshadow divergence is possible (and exists here for `users` membership), which can expose implementation differences.
  - Realistic noise (many groups) can hide regressions if checks are too broad or line-order-sensitive.
- **Study notes**: Verify expected post-state file(s) to confirm whether test asserts only `/etc/group` membership cleanup or also full group entry removal behavior.

### `sources/base-system/shadow/tests/usertools/05_userdel_del_from_group_members/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture for the same scenario.
- **Important symbols/config**:
  - Most entries are `*`-locked with empty admin/member fields.
  - `users:*::` has **no** `foo` member listed, unlike `/etc/group`.
  - `foo:*::` exists as the private group’s secure entry.
- **Dependencies**: Semantically paired with `/etc/group`; tooling may read/write both during account/group operations.
- **Integration role**: Provides consistency checks for user/group deletion flows; also tests behavior when membership is only represented in `/etc/group`.
- **Risks**:
  - Intentional or accidental desync with `/etc/group` may produce tool-dependent outcomes.
  - If test expects strict sync repair, this initial state could affect interpretation.
- **Study notes**: Check harness expectations for whether `userdel` is required to touch `gshadow` member lists when only `/etc/group` contains the member.

### `sources/base-system/shadow/tests/usertools/05_userdel_del_from_group_members/config/etc/passwd`
- **Purpose**: User account fixture including target account `foo`.
- **Important symbols/config**:
  - `foo:x:1000:1000:::/bin/false` marks target user with UID/GID 1000, empty GECOS/home, non-login shell.
  - System accounts provide realistic baseline and UID/GID namespace context.
- **Dependencies**:
  - `foo` primary GID 1000 must match `/etc/group` entry `foo:x:1000:`.
  - Corresponding password-aging/auth record is in `/etc/shadow`.
- **Integration role**: Source of account existence for `userdel`; deletion should remove this record and trigger related group-member cleanup.
- **Risks**:
  - Empty home field for `foo` may bypass home-removal branches, so this fixture isolates group-membership behavior rather than filesystem cleanup.
- **Study notes**: Good fixture for testing pure account database mutation without home directory side effects.

### `sources/base-system/shadow/tests/usertools/05_userdel_del_from_group_members/config/etc/shadow`
- **Purpose**: Secure password/aging fixture corresponding to `/etc/passwd`.
- **Important symbols/config**:
  - `foo:!:12977:0:99999:7:::` indicates locked password entry for target user.
  - Root has a hash; most system users are `*`-locked, typical for non-login/service accounts.
- **Dependencies**: One-to-one account linkage with `/etc/passwd` usernames; deletion should remove `foo` here too.
- **Integration role**: Ensures `userdel` path exercises secure auth DB cleanup alongside passwd/group changes.
- **Risks**:
  - If tests focus only on group-member edits, missing shadow assertions could let partial deletions pass.
- **Study notes**: Confirm whether this test case validates full identity cleanup (`passwd` + `shadow`) in addition to supplementary group member removal.

