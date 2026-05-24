# Research: sources/base-system/shadow/tests/grouptools/groupdel/05_groupdel_delete_group_error_unknown_group/config/etc/login.defs

Source group: `group-006134-e1c469a30333`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupdel/05_groupdel_delete_group_error_unknown_group/config/etc/group`
- **Purpose:** Group database fixture for a `groupdel` negative test (`unknown_group` case).
- **Important symbols/config:** Standard system groups plus `foo1:x:1000:` as a non-system test group entry; `nogroup` at GID `65534`; GID space includes both low system IDs and user-range IDs.
- **Dependencies:** Must stay consistent with `gshadow` group names and with `passwd` primary GIDs for existing users.
- **Integration role:** Baseline state from which test invokes `groupdel` on a group name expected to be absent; presence of many valid groups helps ensure failure is specifically “unknown group,” not malformed DB.
- **Risks:** If target “unknown” name accidentally appears here, test flips from expected error to success/other failure; GID/name drift vs `gshadow` can cause unrelated parser/consistency errors.
- **Study notes:** `foo1` exists in groups but no matching user in `passwd` (user is `bar`), useful for separating “existing group” from “unknown group” paths.

### `sources/base-system/shadow/tests/grouptools/groupdel/05_groupdel_delete_group_error_unknown_group/config/etc/gshadow`
- **Purpose:** Secure group database companion fixture.
- **Important symbols/config:** One line per group, including `foo1:*::`; mostly locked/placeholder passwords (`*`), with `crontab` and `Debian-exim` using `x`.
- **Dependencies:** Name set should mirror `/etc/group`; `groupdel` and shadow libs may update/read both files together.
- **Integration role:** Ensures negative-path behavior is tested with both group DBs present, matching real system semantics.
- **Risks:** Missing/mismatched entries relative to `/etc/group` may trigger consistency failures unrelated to unknown-group handling.
- **Study notes:** Empty admin/member fields (`::`) keep fixture simple and focused on existence checks.

### `sources/base-system/shadow/tests/grouptools/groupdel/05_groupdel_delete_group_error_unknown_group/config/etc/login.defs`
- **Purpose:** Global shadow-tools config fixture to make tool behavior deterministic in test environment.
- **Important symbols/config:** `GID_MIN 100`, `GID_MAX 60000`, `SYSLOG_*` enabled, `USERGROUPS_ENAB yes`, standard Debian-like defaults for auth/account tooling.
- **Dependencies:** Read by shadow utilities (including group/account tools); interacts indirectly with policy decisions.
- **Integration role:** Provides realistic policy context so `groupdel` runs under normal config parsing, not minimal/no-config mode.
- **Risks:** Edits here can unintentionally affect multiple tests (especially account/group creation/deletion policies), causing cross-test regressions.
- **Study notes:** Most options are not specific to this case; primary value is stable environment parity with distro defaults.

### `sources/base-system/shadow/tests/grouptools/groupdel/05_groupdel_delete_group_error_unknown_group/config/etc/passwd`
- **Purpose:** User account fixture used to validate group-delete behavior against existing user primary groups.
- **Important symbols/config:** Includes system users and `bar:x:1000:1000`; user `bar` primary GID is `1000`, aligning with group `foo1` in `/etc/group`.
- **Dependencies:** Must align with `/etc/group` GIDs and `/etc/shadow` usernames.
- **Integration role:** Prevents false positives by ensuring account DB is coherent; also provides realistic constraint context where some groups are user-primary groups.
- **Risks:** If user/group GID mapping breaks, test may fail for consistency reasons instead of unknown-group path.
- **Study notes:** `bar` + `foo1` pairing is a key fixture detail for testing group relations without requiring many custom users.

### `sources/base-system/shadow/tests/grouptools/groupdel/05_groupdel_delete_group_error_unknown_group/config/etc/shadow`
- **Purpose:** Secure password fixture matching `/etc/passwd`.
- **Important symbols/config:** Entries for all passwd users, mostly locked (`*`), `Debian-exim` disabled (`!`), root has hashed password field.
- **Dependencies:** Username set must match `/etc/passwd`; parsed by shadow account tooling.
- **Integration role:** Completes realistic NSS/shadow environment so `groupdel` test runs with full account metadata present.
- **Risks:** Missing user entry or malformed aging fields can cause unrelated account-db errors.
- **Study notes:** Password aging values are uniform and likely irrelevant to this specific `groupdel` failure mode, but important for fixture validity.

