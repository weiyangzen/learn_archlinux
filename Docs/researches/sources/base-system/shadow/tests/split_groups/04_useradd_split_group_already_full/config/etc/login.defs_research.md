# Research: sources/base-system/shadow/tests/split_groups/04_useradd_split_group_already_full/config/etc/login.defs

Source group: `group-006918-1bab0c2a9620`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/split_groups/04_useradd_split_group_already_full/config/etc/group`
- **Purpose:** Group database fixture for a split-group test case where supplementary group membership limits matter.
- **Important symbols/configuration:** `foo:x:999:foo1,foo2,foo3` is the key line; it preloads `foo` with 3 members. System groups and IDs are mostly Debian-like defaults.
- **Dependencies:** Must align with `passwd` users (`foo1`, `foo2`, `foo3`) and `gshadow` group membership for `foo`.
- **Integration role:** Used by `useradd`/group logic under test to evaluate behavior when target group membership is effectively “full” under configured splitting constraints.
- **Risks:** If member lists drift from `gshadow` or users disappear from `passwd`, test semantics can silently change or become invalid.
- **Study notes:** Focus on `foo` (GID 999) and how tools interpret an already-populated member list relative to `MAX_MEMBERS_PER_GROUP`.

### `sources/base-system/shadow/tests/split_groups/04_useradd_split_group_already_full/config/etc/gshadow`
- **Purpose:** Secure group database counterpart to `etc/group` for the same split-group scenario.
- **Important symbols/configuration:** `foo:*::foo1,foo2,foo3` mirrors `group`; `foo3:!::` indicates locked group password state for user-group entry.
- **Dependencies:** Must stay synchronized with `etc/group` membership and group names.
- **Integration role:** Shadow utilities may validate/update both `group` and `gshadow`; this file ensures test coverage includes secure-group consistency.
- **Risks:** Inconsistent membership between `group` and `gshadow` can cause failures unrelated to split-group logic, obscuring root cause.
- **Study notes:** Compare `foo` and `foo1/foo2/foo3` entries line-by-line with `etc/group` during debugging.

### `sources/base-system/shadow/tests/split_groups/04_useradd_split_group_already_full/config/etc/login.defs`
- **Purpose:** Global shadow/login behavior config fixture controlling UID/GID allocation and group-splitting behavior.
- **Important symbols/configuration:** `MAX_MEMBERS_PER_GROUP 2` is the core test lever; also `UID_MIN 1000`, `GID_MIN 100`, and standard defaults for account policy.
- **Dependencies:** Consumed by shadow tools (`useradd`, `groupadd`, related utilities) during account/group modifications.
- **Integration role:** Forces split-group threshold lower than the existing `foo` membership count, setting up “already full” conditions for the test.
- **Risks:** If this value changes, test intent changes immediately; many other defaults are noise but can still affect side behavior if test expands.
- **Study notes:** Treat this file as the behavioral switchboard; verify test harness actually points tools at this fixture rather than host `/etc/login.defs`.

### `sources/base-system/shadow/tests/split_groups/04_useradd_split_group_already_full/config/etc/passwd`
- **Purpose:** User account fixture backing group membership and login shell/home semantics.
- **Important symbols/configuration:** `foo1`/`foo2`/`foo3` exist with UIDs 1000–1002; primary GIDs match their names; shells differ (`foo3` has `/bin/sh`, others `/bin/false`).
- **Dependencies:** Must match `shadow` entries for each username and support `group` member references.
- **Integration role:** Provides resolvable identities for `foo` supplementary members and baseline system accounts expected by shadow tools.
- **Risks:** Missing or mismatched users referenced in `group`/`gshadow` can invalidate split-group assertions.
- **Study notes:** Check whether the test expects adding a new user or modifying existing users; current data already seeds three `foo*` actors.

### `sources/base-system/shadow/tests/split_groups/04_useradd_split_group_already_full/config/etc/shadow`
- **Purpose:** Password-aging/authentication metadata fixture corresponding to `passwd`.
- **Important symbols/configuration:** Most service accounts use `*`; `foo1`/`foo2`/`foo3` are `!`-locked; aging values are consistent defaults.
- **Dependencies:** One-to-one username alignment with `passwd` is required.
- **Integration role:** Ensures account state is coherent enough for shadow utilities to operate while keeping test users non-login-capable.
- **Risks:** Username mismatches with `passwd` can trigger account database errors that mask group-splitting behavior.
- **Study notes:** For this test family, `shadow` is mostly structural validity support, not the primary behavior driver; prioritize consistency checks over auth semantics.

