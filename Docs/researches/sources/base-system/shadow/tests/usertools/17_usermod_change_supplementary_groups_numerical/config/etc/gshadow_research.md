# Research: sources/base-system/shadow/tests/usertools/17_usermod_change_supplementary_groups_numerical/config/etc/gshadow

Source group: `group-007375-76a50217120b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/17_usermod_change_supplementary_groups_numerical/config/etc/group`
- **Purpose:** Test fixture for `/etc/group` in a `usermod` case focused on changing supplementary groups via **numeric** group identifiers.
- **Important symbols/config:**
  - Canonical system groups with fixed GIDs (`root:0`, `adm:4`, `users:100`, `nogroup:65534`, etc.).
  - Test account group `foo:x:1000:` (primary group for user `foo`).
  - `foo` is pre-seeded as a supplementary member in several groups (`adm`, `lp`, `fax`, `floppy`, `users`), giving the test meaningful “before” state.
- **Dependencies:** Must align with `passwd` (usernames/primary GIDs) and broadly with `gshadow` membership records.
- **Integration role:** Primary source `usermod` mutates when updating supplementary memberships; likely compared against expected post-change output.
- **Risks:** Any GID/name mismatch or drift vs `gshadow` can make failures ambiguous (tool behavior vs fixture inconsistency).
- **Study notes:** Track membership deltas for `foo` by **GID** rather than group name to confirm numeric-path parsing.

### `sources/base-system/shadow/tests/usertools/17_usermod_change_supplementary_groups_numerical/config/etc/gshadow`
- **Purpose:** Companion secure group database fixture for the same `usermod` supplementary-group test.
- **Important symbols/config:**
  - Standard `gshadow` 4-field structure: `group:passwd:admins:members`.
  - Most entries use `*` (no direct group password); some use `x` (`crontab`, `Debian-exim`).
  - `foo` appears in multiple admin/member slots (for example `fax`, `cdrom`, `floppy`, `tty`), creating non-trivial preconditions.
- **Dependencies:** Coupled with `/etc/group`; `usermod` implementations commonly update both files for consistency.
- **Integration role:** Verifies whether supplementary-group changes are propagated into secure group membership/admin fields correctly.
- **Risks:** Visible intentional-looking divergence from `group` (for example `tty`/`cdrom`/`users`) can be either deliberate edge coverage or a maintenance hazard if unintended.
- **Study notes:** In analysis, distinguish member-list edits from admin-list edits; tests may care about one and tolerate the other.

### `sources/base-system/shadow/tests/usertools/17_usermod_change_supplementary_groups_numerical/config/etc/passwd`
- **Purpose:** User account baseline fixture used by `usermod` test execution.
- **Important symbols/config:**
  - `foo:x:1000:1000::/home/foo:/bin/false` defines target user UID/GID 1000.
  - Primary GID linkage: `foo` user depends on group `foo` in `/etc/group`.
  - System accounts and service users (`daemon`, `www-data`, `Debian-exim`, etc.) provide realistic table density.
- **Dependencies:** Cross-checks with `/etc/group` for primary GID existence and with `/etc/shadow` for password-aging/account lock state.
- **Integration role:** Supplies identity records that `usermod` reads before mutating group memberships.
- **Risks:** If UID/GID or username diverges from group/shadow fixtures, membership-change behavior may fail before the intended assertion point.
- **Study notes:** For this case, primary identity is stable; focus validation on supplementary membership side effects in group databases.

### `sources/base-system/shadow/tests/usertools/17_usermod_change_supplementary_groups_numerical/config/etc/shadow`
- **Purpose:** Authentication/aging fixture complementing `passwd` for the same test environment.
- **Important symbols/config:**
  - Locked/non-login markers are present (`!` for `foo` and `Debian-exim`, `*` for many system users).
  - `root` has a hashed password entry; aging fields are populated consistently (`lastchg`, `min`, `max`, `warn`).
- **Dependencies:** Must remain username-aligned with `passwd`; typically not the mutation target for supplementary group changes.
- **Integration role:** Ensures account database is complete enough that `usermod` operates in a realistic shadow-enabled setup.
- **Risks:** Minimal direct risk to this specific test goal; breakage here would usually cause setup/auth parsing failures rather than group-update regressions.
- **Study notes:** Treat as environmental support fixture; unless test explicitly touches password/account flags, expected diffs should be in `group`/`gshadow`, not `shadow`.

