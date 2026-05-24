# Research: sources/base-system/shadow/tests/usertools/userdel/07_userdel_usergroup_not_primary/data/userdel.out

Source group: `group-008004-e057c6b599c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/07_userdel_usergroup_not_primary/data/group`
- **Purpose**: `/etc/group` fixture for a `userdel` edge case where a same-name group (`foo`) exists but should not be auto-removed as the user’s primary group.
- **Important symbols/config**:
  - `foo:x:1002:` (target group mentioned in expected warning).
  - `foo1:x:1000:` and `foo2:x:1001:` provide nearby custom groups/UIDs for contrast.
  - Standard system groups are present to mimic a realistic namespace.
- **Dependencies**: Consumed with `passwd`/`gshadow` by shadow-utils account/group logic.
- **Integration role**: Supplies the group-side condition that triggers `userdel`’s “group not removed” path.
- **Risks**:
  - No member lists on `foo`/`foo1`/`foo2`; test relies purely on GID/name relationships.
  - If harness assumptions about pre/post state differ, interpretation can be ambiguous.
- **Study notes**: Confirm in the test driver whether this file is input state or expected post-state, since `passwd` lacks `foo`.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/07_userdel_usergroup_not_primary/data/gshadow`
- **Purpose**: `/etc/gshadow` companion fixture aligned with `group`.
- **Important symbols/config**:
  - `foo:*::`, `foo1:*::`, `foo2:*::` match the custom groups.
  - Most entries use `*` (locked/no usable group password); some system groups use `x`.
- **Dependencies**: Must stay synchronized with `group` entry names for parser consistency.
- **Integration role**: Ensures shadow-group metadata exists so `userdel` group handling runs in a realistic dual-file setup.
- **Risks**:
  - Drift between `group` and `gshadow` names can cause unrelated failures.
- **Study notes**: Verify whether test asserts both files after execution or only checks stderr.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/07_userdel_usergroup_not_primary/data/passwd`
- **Purpose**: `/etc/passwd` fixture for the deletion scenario.
- **Important symbols/config**:
  - Custom account present: `foo2:x:1001:1001:::/bin/false`.
  - No `foo` entry appears in this snapshot.
  - System accounts provide baseline realism.
- **Dependencies**: Cross-referenced with `shadow` by username and with `group` via primary GID.
- **Integration role**: Defines user-side state against which `userdel` decides whether same-name group cleanup is valid.
- **Risks**:
  - Missing `foo` line makes scenario non-obvious without harness context.
- **Study notes**: Check the test script for command target and whether `foo` existed before action (or is already removed in expected state).

### FILE: `sources/base-system/shadow/tests/usertools/userdel/07_userdel_usergroup_not_primary/data/shadow`
- **Purpose**: `/etc/shadow` fixture corresponding to `passwd`.
- **Important symbols/config**:
  - Entries include `foo2:!` (locked account) and `Debian-exim:!`.
  - No `foo` shadow entry appears.
- **Dependencies**: Must match usernames in `passwd`; shadow-utils tools require consistency.
- **Integration role**: Completes account-auth dataset so `userdel` operates under normal shadow-enabled conditions.
- **Risks**:
  - Username mismatch with `passwd` would invalidate the test for the wrong reason.
- **Study notes**: Validate that absence of `foo` here is intentional for expected-post-state fixtures.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/07_userdel_usergroup_not_primary/data/userdel.out`
- **Purpose**: Expected diagnostic output from `userdel`.
- **Important symbols/config**:
  - Exact message: `group foo not removed because it is not the primary group of user foo.`
- **Dependencies**: Tied to stderr text matching in the test harness.
- **Integration role**: Encodes the behavioral contract: `userdel` should warn and keep group `foo` when it is not the deleted user’s primary group.
- **Risks**:
  - String-exact assertions are brittle to wording/punctuation/localization changes.
- **Study notes**: If tests fail after upstream message tweaks, prefer semantic matching or update expected text deliberately.

