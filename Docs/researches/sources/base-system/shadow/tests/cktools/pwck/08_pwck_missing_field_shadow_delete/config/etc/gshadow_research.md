# Research: sources/base-system/shadow/tests/cktools/pwck/08_pwck_missing_field_shadow_delete/config/etc/gshadow

Source group: `group-004960-2a8d896c765d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/08_pwck_missing_field_shadow_delete/config/etc/group`
- **Purpose:** Group database fixture for a `pwck`-focused test case; provides valid baseline groups plus test user group `foo`.
- **Important symbols/configuration:** Standard `name:x:gid:members` format; `foo:x:1000:` aligns with test user. Most groups have empty member lists to reduce side effects.
- **Dependencies:** Must stay consistent with `/etc/passwd` primary GIDs (`0,1,2,3,65534,60,12,8,13,34,1000`) and `/etc/gshadow` group-name set.
- **Integration role:** Acts as the authoritative GID map so `pwck` can validate passwd primary-group references while the test targets shadow-format behavior.
- **Risks:** If a required GID/group name is removed or renamed, test may fail for the wrong reason (group mismatch instead of shadow-field defect).
- **Study notes:** `foo` group presence is essential; this file itself appears structurally valid and not the intended corruption source.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/08_pwck_missing_field_shadow_delete/config/etc/gshadow`
- **Purpose:** Secure group database companion fixture for `/etc/group`.
- **Important symbols/configuration:** Uses `group:passwd:admins:members`; most entries are `*::` (locked/no explicit admins/members), with `crontab` and `Debian-exim` using `x`.
- **Dependencies:** Group names must mirror `/etc/group` entries one-to-one for clean consistency checks.
- **Integration role:** Keeps group/gshadow consistency valid so the test can isolate passwd/shadow behavior.
- **Risks:** Name drift versus `/etc/group` could introduce unrelated validation noise.
- **Study notes:** `foo:*::` exists, so test user group metadata is present and not intentionally malformed here.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/08_pwck_missing_field_shadow_delete/config/etc/passwd`
- **Purpose:** Account database fixture consumed by `pwck` alongside `/etc/shadow`.
- **Important symbols/configuration:** Uses shadow-indirection marker `x` in password field. Test account is `foo:x:1000:1000::/home:/bin/sh`.
- **Dependencies:** Usernames should have matching entries in `/etc/shadow`; primary GIDs must exist in `/etc/group`.
- **Integration role:** Provides the canonical account list that `pwck` cross-checks against shadow entries and group mapping.
- **Risks:** `foo` home is `/home` (not user-specific) and many service/system assumptions are minimal; future stricter checks could add warnings unrelated to target defect.
- **Study notes:** Username set matches shadow set in this fixture, so expected failure trigger is format-level, not missing-user mismatch.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/08_pwck_missing_field_shadow_delete/config/etc/shadow`
- **Purpose:** Shadow password fixture containing the likely intentional corruption for this test case.
- **Important symbols/configuration:** Standard shadow lines should have 9 fields. `foo:!:12977:0:99999:7::` appears to have only 8 fields (missing final reserved field).
- **Dependencies:** Must map usernames from `/etc/passwd`; field-count validity is directly checked by `pwck`.
- **Integration role:** Core fault injector for `08_pwck_missing_field_shadow_delete`; drives the “wrong number of fields” path and deletion prompt/behavior.
- **Risks:** If tooling auto-normalizes trailing empty field or parser behavior changes, the test may stop exercising the intended fatal-format branch.
- **Study notes:** This file is the primary target for analysis; focus on `foo` line field counting and expected delete-on-invalid-entry flow.

