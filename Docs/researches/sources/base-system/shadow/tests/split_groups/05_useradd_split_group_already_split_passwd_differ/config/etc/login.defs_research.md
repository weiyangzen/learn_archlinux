# Research: sources/base-system/shadow/tests/split_groups/05_useradd_split_group_already_split_passwd_differ/config/etc/login.defs

Source group: `group-006922-5213d70eca9d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/split_groups/05_useradd_split_group_already_split_passwd_differ/config/etc/group`
- **Purpose:** Seed `/etc/group` for a split-group edge case where one logical group (`foo`, GID `999`) is already split across multiple lines.
- **Important symbols/config:**
  - `foo:pass1:999:foo1,foo2`
  - `foo:pass2:999:foo3`
  - Same group name + GID, but different group password fields (`pass1` vs `pass2`).
- **Dependencies:** Interacts with `MAX_MEMBERS_PER_GROUP=2` in `login.defs` and membership/account existence in `passwd` (`foo1`, `foo2`, `foo3`).
- **Integration role:** Core test input for `useradd`/group update logic under split-group handling; validates behavior when pre-split entries are not identical.
- **Risks:** Ambiguous canonical group password when multiple split lines disagree; tooling may overwrite, collapse, or reorder entries incorrectly.
- **Study notes:** This file is the main trigger for the “passwd differ” scenario; focus on whether operations preserve split structure and semantics.

### `sources/base-system/shadow/tests/split_groups/05_useradd_split_group_already_split_passwd_differ/config/etc/gshadow`
- **Purpose:** Shadow-group companion for the split-group test.
- **Important symbols/config:**
  - `foo:*::foo1,foo2,foo3` (single consolidated membership in gshadow)
  - `foo3:!::` (user-specific locked group password entry for account `foo3`)
- **Dependencies:** Must remain consistent with `/etc/group` split entries and `/etc/passwd` users.
- **Integration role:** Tests whether group-management code reconciles split `/etc/group` with non-split `/etc/gshadow`.
- **Risks:** Divergence between group and gshadow membership/password state; update paths may desync if they assume 1:1 line mapping.
- **Study notes:** Notably, `/etc/group` is split while `/etc/gshadow` is not; this asymmetry is likely intentional for regression coverage.

### `sources/base-system/shadow/tests/split_groups/05_useradd_split_group_already_split_passwd_differ/config/etc/login.defs`
- **Purpose:** Configure account/group creation behavior for test reproducibility.
- **Important symbols/config:**
  - `MAX_MEMBERS_PER_GROUP 2` (key split-group trigger)
  - `UID_MIN 1000`, `GID_MIN 100` (normal allocation ranges)
  - Standard shadow defaults for PASS_* and logging.
- **Dependencies:** Consumed by `useradd`/`groupadd` logic during test actions.
- **Integration role:** Forces or validates split-group behavior when member count exceeds threshold.
- **Risks:** If parser ignores `MAX_MEMBERS_PER_GROUP` or applies it inconsistently, test intent breaks.
- **Study notes:** Most entries are baseline distro defaults; `MAX_MEMBERS_PER_GROUP` is the scenario-defining control.

### `sources/base-system/shadow/tests/split_groups/05_useradd_split_group_already_split_passwd_differ/config/etc/passwd`
- **Purpose:** Provide account database backing the group-membership scenario.
- **Important symbols/config:**
  - Users `foo1` (UID 1000), `foo2` (1001), `foo3` (1002) exist.
  - `foo1`/`foo2` have disabled shells (`/bin/false`); `foo3` has `/bin/sh` and `/home/foo3`.
- **Dependencies:** Must align with `/etc/group` and `/etc/gshadow` memberships.
- **Integration role:** Ensures referenced group members are real accounts so user/group tools can process membership safely.
- **Risks:** Behavioral differences if account shell/home state affects useradd/usermod flows in tests.
- **Study notes:** Mixed account states help ensure logic is not accidentally tied to “normal login user” assumptions.

### `sources/base-system/shadow/tests/split_groups/05_useradd_split_group_already_split_passwd_differ/config/etc/shadow`
- **Purpose:** Credential-aging backing file for accounts in `passwd`.
- **Important symbols/config:**
  - `foo1`, `foo2`, `foo3` are locked (`!`), with standard aging fields.
  - System accounts mostly `*`-locked; root has a hash.
- **Dependencies:** Must match user list in `passwd`.
- **Integration role:** Completes realistic NSS/auth dataset so account tools operate in a valid environment during split-group tests.
- **Risks:** Minimal for split-group logic directly, but malformed user-shadow alignment could cause unrelated test failures.
- **Study notes:** This file is mostly fixture completeness; split-group behavior is driven primarily by `group` + `gshadow` + `login.defs`.

