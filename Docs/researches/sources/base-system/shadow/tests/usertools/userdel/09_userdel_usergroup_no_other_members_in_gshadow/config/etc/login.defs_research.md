# Research: sources/base-system/shadow/tests/usertools/userdel/09_userdel_usergroup_no_other_members_in_gshadow/config/etc/login.defs

Source group: `group-008010-cdbb46c9d8cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/userdel/09_userdel_usergroup_no_other_members_in_gshadow/config/etc/group`

- **Purpose**: Group database fixture for `userdel` test `09_userdel_usergroup_no_other_members_in_gshadow`.
- **Important symbols/configuration**:
  - `users:x:100:foo` adds `foo` as supplementary member of `users`.
  - `foo:x:1000:foo2` defines private group `foo` (GID 1000) with `foo2` listed as member.
  - `foo2:x:1001:` defines private group for `foo2` with no listed members.
- **Dependencies**: Must align with `/etc/passwd` GIDs and `/etc/gshadow` group names.
- **Integration role**: Provides the visible group-membership state that `userdel`/group cleanup logic inspects.
- **Risks**: Membership for group `foo` conflicts with `/etc/gshadow` (which has no members), creating intentional split-brain data.
- **Study notes**: This file is the primary source of the “other member exists” signal (`foo2` in group `foo`).

### `sources/base-system/shadow/tests/usertools/userdel/09_userdel_usergroup_no_other_members_in_gshadow/config/etc/gshadow`

- **Purpose**: Shadow-group fixture paired with `/etc/group` for consistency/consistency-break testing.
- **Important symbols/configuration**:
  - All groups have locked/placeholder passwords (`*` or `x`), no admins, no members.
  - `foo:*::` and `foo2:*::` explicitly contain empty member lists.
- **Dependencies**: Name/GID correspondence with `/etc/group`; tooling may consult gshadow membership during deletions.
- **Integration role**: Encodes the “no other members in gshadow” condition referenced by test name.
- **Risks**: Divergence from `/etc/group` (`foo` has member `foo2` there) can expose precedence/merge bugs.
- **Study notes**: Key edge case is whether deletion logic trusts `group`, `gshadow`, or requires reconciliation.

### `sources/base-system/shadow/tests/usertools/userdel/09_userdel_usergroup_no_other_members_in_gshadow/config/etc/login.defs`

- **Purpose**: Behavior control for shadow utilities in the test environment.
- **Important symbols/configuration**:
  - `USERGROUPS_ENAB yes` is the critical switch: userdel may remove a user’s private group when empty.
  - `UID_MIN 1000`, `GID_MIN 1000` place `foo`/`foo2` in regular-user range.
  - Other values are mostly distro-default context.
- **Dependencies**: Consumed by `userdel`/`useradd` behavior; interpreted alongside passwd/group state.
- **Integration role**: Enables automatic user-group cleanup path under test.
- **Risks**: If this flag were off, the test intent would not be exercised.
- **Study notes**: For this testcase, almost everything is background except `USERGROUPS_ENAB`.

### `sources/base-system/shadow/tests/usertools/userdel/09_userdel_usergroup_no_other_members_in_gshadow/config/etc/passwd`

- **Purpose**: User account fixture defining identities and primary groups.
- **Important symbols/configuration**:
  - `foo:x:1000:1000:::/bin/false` ties `foo` to primary group `foo` (GID 1000).
  - `foo2:x:1001:1001:::/bin/false` ties `foo2` to primary group `foo2` (GID 1001).
  - System accounts provide realistic baseline noise.
- **Dependencies**: Must match `/etc/group`/`/etc/shadow` usernames and GIDs.
- **Integration role**: Supplies target user(s) and user-group mapping that `userdel` acts on.
- **Risks**: Empty home/gecos and `/bin/false` are fine for tests but non-interactive by design.
- **Study notes**: Primary-group linkage (`foo`→GID 1000) is central to usergroup deletion semantics.

### `sources/base-system/shadow/tests/usertools/userdel/09_userdel_usergroup_no_other_members_in_gshadow/config/etc/shadow`

- **Purpose**: Password-aging/authentication fixture completing passwd entries.
- **Important symbols/configuration**:
  - `foo:!:` and `foo2:!:` indicate locked passwords.
  - Consistent aging fields (`12977:0:99999:7`) across most accounts.
- **Dependencies**: Must contain one line per passwd user.
- **Integration role**: Primarily structural for account validity in test harness; not the main variable under test.
- **Risks**: Minimal for this scenario; malformed shadow entries would break tool parsing early.
- **Study notes**: Relevant mostly as required integrity data so `userdel` can run against a coherent account DB set.

