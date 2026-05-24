# Research: sources/base-system/shadow/tests/usertools/userdel/06_userdel_no_usergroup/config/etc/login.defs

Source group: `group-007998-bb863cef8493`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/userdel/06_userdel_no_usergroup/config/etc/group`
- **Purpose**: Test fixture for group database state before running `userdel` in the `06_userdel_no_usergroup` scenario.
- **Important symbols/configuration**:
  - `users:x:100:foo` makes `foo` a supplementary member of `users`.
  - `foo1:x:1000:` and `foo2:x:1001:` exist, but there is **no** group named `foo`.
- **Dependencies**:
  - Must align with `passwd` primary GIDs (`foo` uses GID `1000`, mapping to group `foo1`).
  - Must align with `gshadow` group name set.
- **Integration role**:
  - Encodes the key edge case: user `foo` does not have a same-name private group, even though `USERGROUPS_ENAB` may be enabled.
- **Risks**:
  - Easy to misread `foo1` as `foo`’s user-private group by convention, but name mismatch is intentional and behaviorally important.
- **Study notes**:
  - Verify expected `userdel` effects: remove `foo` user entries and supplementary membership, but do not delete unrelated groups by mistaken name/ownership assumptions.

### `sources/base-system/shadow/tests/usertools/userdel/06_userdel_no_usergroup/config/etc/gshadow`
- **Purpose**: Secure-group companion fixture to `group`.
- **Important symbols/configuration**:
  - Same group namespace as `group` (includes `foo1`, `foo2`, no `foo` group).
  - Most entries use locked passwords (`*`), with some `x` placeholders (`crontab`, `Debian-exim`).
- **Dependencies**:
  - Must stay synchronized with `group` for group existence and names.
- **Integration role**:
  - Ensures `userdel`/group-handling logic is tested with both public and secure group databases present.
- **Risks**:
  - Any name drift vs `group` can create false failures unrelated to the userdel behavior under test.
- **Study notes**:
  - Check whether test assertions include `gshadow` cleanup/update semantics, not just `group`.

### `sources/base-system/shadow/tests/usertools/userdel/06_userdel_no_usergroup/config/etc/login.defs`
- **Purpose**: Configuration fixture controlling shadow tool behavior during test execution.
- **Important symbols/configuration**:
  - `USERGROUPS_ENAB yes` is the key toggle for this scenario.
  - Standard UID/GID ranges (`UID_MIN/GID_MIN 1000`) and default operational settings.
- **Dependencies**:
  - Parsed by shadow utilities (`useradd/userdel/usermod`) in test runtime.
- **Integration role**:
  - Provides policy context that could trigger user-private-group deletion logic, making the “no matching usergroup” case meaningful.
- **Risks**:
  - Behavior can differ if runtime tool version interprets `USERGROUPS_ENAB` differently or ignores parts under PAM-centric setups.
- **Study notes**:
  - Focus on how `userdel` decides “user’s group” (name-based vs GID-based heuristics), given this config.

### `sources/base-system/shadow/tests/usertools/userdel/06_userdel_no_usergroup/config/etc/passwd`
- **Purpose**: User account fixture used as primary deletion target state.
- **Important symbols/configuration**:
  - `foo:x:1000:1000:::/bin/false`
  - `foo2:x:1001:1001:::/bin/false`
  - `foo` primary GID is `1000` (group `foo1` in `group`), again with no `foo` group.
- **Dependencies**:
  - One-to-one account identity linkage with `shadow`.
  - GID linkage into `group`.
- **Integration role**:
  - Establishes the subject account (`foo`) whose deletion should exercise no-usergroup handling.
- **Risks**:
  - Empty GECOS/home fields are unusual and may affect unrelated tooling, though likely intentional for minimal test data.
- **Study notes**:
  - Confirm expected post-delete: `foo` removed here; `foo2` unaffected; primary group handling must not over-delete.

### `sources/base-system/shadow/tests/usertools/userdel/06_userdel_no_usergroup/config/etc/shadow`
- **Purpose**: Password/aging fixture corresponding to `passwd`.
- **Important symbols/configuration**:
  - `foo:!:` and `foo2:!:` indicate locked accounts.
  - Standard aging fields (`:0:99999:7:::` pattern).
- **Dependencies**:
  - Must match usernames present in `passwd`.
- **Integration role**:
  - Ensures deletion path updates both account databases, not just `passwd`.
- **Risks**:
  - Desynchronization with `passwd` could mask or confound userdel test intent.
- **Study notes**:
  - Validate that deleting `foo` removes its shadow entry and leaves unrelated locked users intact.

