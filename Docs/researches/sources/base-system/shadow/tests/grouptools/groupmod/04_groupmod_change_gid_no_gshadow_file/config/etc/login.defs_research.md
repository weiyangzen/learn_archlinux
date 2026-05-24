# Research: sources/base-system/shadow/tests/grouptools/groupmod/04_groupmod_change_gid_no_gshadow_file/config/etc/login.defs

Source group: `group-006174-28a17d30d493`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/grouptools/groupmod/04_groupmod_change_gid_no_gshadow_file/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupmod/04_groupmod_change_gid_no_gshadow_file/config/etc/group)
- **Purpose:** Primary group database fixture for a `groupmod` test case focused on changing a GID.
- **Important symbols/config:**
  - Standard `/etc/group` format: `name:passwd:GID:members`.
  - Target-like custom entry: `foo:x:1000:` (no listed members).
  - Dense baseline of system groups (0..102 and 65534), so GID collision behavior can be tested.
- **Dependencies:** Consumed by `groupmod`; consistency expected with `/etc/gshadow`, and potentially with `/etc/passwd` if any user’s primary GID matches a modified group.
- **Integration role:** Core mutable input for the test; this is the file expected to change when `groupmod` updates a group GID.
- **Risks:**  
  - If requested new GID already exists, operation should fail unless override options are used.  
  - If `foo` had users with primary GID 1000, passwd rewrites would be required (not evident here).
- **Study notes:** Verify expected post-state of `foo` GID and whether ordering/formatting of lines is preserved by the tool.

### [sources/base-system/shadow/tests/grouptools/groupmod/04_groupmod_change_gid_no_gshadow_file/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupmod/04_groupmod_change_gid_no_gshadow_file/config/etc/gshadow)
- **Purpose:** Shadow-group database fixture (secure group metadata).
- **Important symbols/config:**
  - `/etc/gshadow` format: `name:passwd:admins:members`.
  - Most entries use `*` (locked/no group password), `foo:*::`.
  - `crontab` and `Debian-exim` use `x` as password marker.
- **Dependencies:** Normally paired with `/etc/group`; `groupmod` may update both when present.
- **Integration role:** Despite test name (“no_gshadow_file”), this fixture exists in config; likely used as baseline material that may be removed/ignored by harness at execution time.
- **Risks:** Ambiguity between test name and fixture contents can hide the real assertion path (missing-file handling vs normal dual-file updates).
- **Study notes:** Check test driver/setup to confirm whether this file is deleted before running `groupmod`.

### [sources/base-system/shadow/tests/grouptools/groupmod/04_groupmod_change_gid_no_gshadow_file/config/etc/login.defs](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupmod/04_groupmod_change_gid_no_gshadow_file/config/etc/login.defs)
- **Purpose:** Global shadow-suite defaults fixture for account/group tooling behavior.
- **Important symbols/config (most relevant here):**
  - `GID_MIN 100`, `GID_MAX 60000` (range policy for automatic group ID allocation).
  - General auth/login defaults (`PASS_*`, `ENV_*`, `TTYPERM`, etc.) present but mostly orthogonal to direct `groupmod -g` behavior.
- **Dependencies:** Read by shadow utilities for policy defaults; interaction depends on which options `groupmod` is invoked with.
- **Integration role:** Provides realistic system context for tests, even when specific case mainly targets group DB mutation.
- **Risks:** Test outcomes can drift if defaults influence validation paths (e.g., range checks) and are changed in fixture.
- **Study notes:** Confirm whether tested `groupmod` invocation depends on default GID policy or uses explicit flags that bypass range constraints.

### [sources/base-system/shadow/tests/grouptools/groupmod/04_groupmod_change_gid_no_gshadow_file/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupmod/04_groupmod_change_gid_no_gshadow_file/config/etc/passwd)
- **Purpose:** User account database fixture; needed to validate side effects of group ID changes on primary group mappings.
- **Important symbols/config:**
  - `/etc/passwd` format includes primary GID field.
  - No user shown with primary GID `1000` (the `foo` group’s GID in `/etc/group`), so expected passwd-side impact is likely none.
- **Dependencies:** `groupmod` may scan/update passwd entries if changing a group GID used as users’ primary GID.
- **Integration role:** Guard file to ensure test can detect unwanted or missing passwd rewrites.
- **Risks:** If hidden users are added later with GID 1000, expected results would change materially.
- **Study notes:** In assertions, verify passwd remains unchanged unless the test explicitly expects propagation.

### [sources/base-system/shadow/tests/grouptools/groupmod/04_groupmod_change_gid_no_gshadow_file/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/grouptools/groupmod/04_groupmod_change_gid_no_gshadow_file/config/etc/shadow)
- **Purpose:** Password-hash/aging database fixture for user accounts.
- **Important symbols/config:**
  - Standard shadow fields with aging defaults; many system accounts locked (`*`), `Debian-exim` has `!`.
  - No direct group ID data is stored here.
- **Dependencies:** Used by account/password tools; generally independent from `groupmod` GID changes.
- **Integration role:** Completes realistic `/etc` account set for isolated test environment.
- **Risks:** Low for this specific scenario; accidental modifications would indicate unintended tool side effects.
- **Study notes:** Expect unchanged content in this test; useful as a negative-control file in regression checks.

