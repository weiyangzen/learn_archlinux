# Research: sources/base-system/shadow/tests/failures/groupdel/03_groupdel_gshadow_open_failure/config/etc/login.defs

Source group: `group-005281-964af5b62ba5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/groupdel/03_groupdel_gshadow_open_failure/config/etc/group`
- **Purpose:** Group database fixture for a `groupdel` failure test case; defines the group universe including target candidate `foo`.
- **Important symbols/config:** Standard `/etc/group` entries plus `foo:x:1002:`. No members listed for `foo`, and no obvious privileged/system coupling.
- **Dependencies:** Must stay structurally aligned with `config/etc/gshadow` (same group names expected). Indirectly related to `config/etc/passwd` via users’ primary GIDs.
- **Integration role:** Primary input file that `groupdel` parses to find/delete a group record.
- **Risks:** If `foo` is removed/renamed or GID changes, test intent can drift. Divergence from `gshadow` can shift failure mode away from “gshadow open failure” into data-consistency errors.
- **Study notes:** `foo` appears deliberately isolated for safe deletion-path testing.

### `sources/base-system/shadow/tests/failures/groupdel/03_groupdel_gshadow_open_failure/config/etc/gshadow`
- **Purpose:** Shadow group database fixture paired with `/etc/group` for the same test.
- **Important symbols/config:** Mirrors group names from `/etc/group`, including `foo:x::`; most system groups use `*` locked passwords, while some (`crontab`, `Debian-exim`, `foo`) use `x`.
- **Dependencies:** Tight 1:1 name correspondence with `/etc/group` is critical for shadow-utils behavior.
- **Integration role:** File whose open/access is expected to fail in this scenario (per test directory name), exercising error handling in `groupdel`.
- **Risks:** Format or membership mismatch with `/etc/group` can trigger alternate failures. Password-field marker differences (`*` vs `x`) may matter if parser logic changes.
- **Study notes:** Keep this file present and valid unless the harness explicitly manipulates permissions/path to induce open failure.

### `sources/base-system/shadow/tests/failures/groupdel/03_groupdel_gshadow_open_failure/config/etc/login.defs`
- **Purpose:** Baseline shadow-utils configuration fixture used during command execution in the test environment.
- **Important symbols/config:** Includes common defaults like `MAIL_DIR`, `ENV_PATH`, `UID_MIN/MAX`, `GID_MIN/MAX`, password aging settings, and `USERGROUPS_ENAB yes`.
- **Dependencies:** Consumed by shadow utilities via config parsing; not group data itself but can influence utility behavior/policy.
- **Integration role:** Provides deterministic config context so failure attribution stays on gshadow open handling rather than missing defaults.
- **Risks:** Upstream parser changes or deprecated keys can introduce warnings/noise; `USERGROUPS_ENAB` could affect neighboring tests if reused broadly.
- **Study notes:** For this specific case, most settings are background context; only keep file syntactically valid and stable.

### `sources/base-system/shadow/tests/failures/groupdel/03_groupdel_gshadow_open_failure/config/etc/passwd`
- **Purpose:** User account fixture for the test rootfs.
- **Important symbols/config:** Standard system/service users; no `foo` user entry.
- **Dependencies:** Cross-checks against `/etc/group` via primary GIDs. Includes `Debian-exim` user with GID 102 matching group fixture.
- **Integration role:** Lets `groupdel` validate whether target group is primary for any user.
- **Risks:** Adding a user with primary GID `1002` would change expected behavior from gshadow-open failure to “group in use” style failure.
- **Study notes:** Current data keeps `foo` group apparently unused by primary group mappings, isolating test focus.

### `sources/base-system/shadow/tests/failures/groupdel/03_groupdel_gshadow_open_failure/config/etc/shadow`
- **Purpose:** Password-shadow fixture paired with `passwd`.
- **Important symbols/config:** Entries correspond to passwd users; mostly locked (`*`), `Debian-exim` uses `!`, root has a hash.
- **Dependencies:** Must remain aligned with `/etc/passwd` usernames for consistent account DB parsing.
- **Integration role:** Mostly environmental completeness for shadow-utils execution; not central to group deletion logic.
- **Risks:** Username mismatch with `/etc/passwd` can cause unrelated account-db errors during setup/execution.
- **Study notes:** No `foo` user here either, reinforcing that test target is group-only lifecycle/error handling.

