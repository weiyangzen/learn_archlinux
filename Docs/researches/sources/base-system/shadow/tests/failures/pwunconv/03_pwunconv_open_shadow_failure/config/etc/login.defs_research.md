# Research: sources/base-system/shadow/tests/failures/pwunconv/03_pwunconv_open_shadow_failure/config/etc/login.defs

Source group: `group-005457-dea6506ff77e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/pwunconv/03_pwunconv_open_shadow_failure/config/etc/group`
- **Purpose:** Group database fixture for a `pwunconv` failure-path test.
- **Important symbols/config:** Standard Debian-like system groups; `foo:x:1000:` custom non-system group; `shadow:x:42:` present (relevant to shadow-file access semantics).
- **Dependencies:** Must stay name/GID-consistent with `/etc/passwd` primary GIDs and with `/etc/gshadow` group names.
- **Integration role:** Provides baseline group resolution while the test exercises `pwunconv` behavior when shadow handling fails.
- **Risks:** Entry drift vs `gshadow` or `passwd` can cause unrelated failures; missing members lists are intentional but can hide membership-edge cases.
- **Study notes:** Check test harness assertions for whether only shadow-open failure is expected, not group parsing failures.

### FILE: `sources/base-system/shadow/tests/failures/pwunconv/03_pwunconv_open_shadow_failure/config/etc/gshadow`
- **Purpose:** Shadow-group database fixture paired with `/etc/group`.
- **Important symbols/config:** Most passwords are `*` (locked); `crontab` and `Debian-exim` use `x`; all admin/member fields empty.
- **Dependencies:** One-to-one group-name alignment with `/etc/group` is required.
- **Integration role:** Keeps group-shadow state realistic so `pwunconv` failure case isolates passwd/shadow handling, not group-shadow conversion issues.
- **Risks:** Non-`*` entries (`x`) may affect parsers expecting uniform lock markers; mismatches with `/etc/group` can break fixture validity.
- **Study notes:** Verify whether this test ever touches group-shadow code paths or only includes this for full `/etc` realism.

### FILE: `sources/base-system/shadow/tests/failures/pwunconv/03_pwunconv_open_shadow_failure/config/etc/login.defs`
- **Purpose:** Default `shadow` suite policy/config fixture.
- **Important symbols/config:** `MAIL_DIR`, `ENV_SUPATH`, `ENV_PATH` set; password aging defaults (`PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`); UID/GID ranges (`UID_MIN 1000`, `GID_MIN 100`); logging and login behavior toggles.
- **Dependencies:** Consumed by shadow utilities (including account-management tools) and may be indirectly read during test runs.
- **Integration role:** Stabilizes tool behavior to distro-like defaults so failure outcome is tied to shadow open failure, not undefined config.
- **Risks:** If parser expectations change, obsolete keys/comments could trigger warnings/noise; policy values can influence unrelated tests sharing fixture patterns.
- **Study notes:** For root-cause analysis, confirm whether `pwunconv` reads any of these keys in this code path or ignores them.

### FILE: `sources/base-system/shadow/tests/failures/pwunconv/03_pwunconv_open_shadow_failure/config/etc/passwd`
- **Purpose:** Primary account database fixture in “shadow-enabled” form (`x` in password field).
- **Important symbols/config:** Typical system accounts plus `foo:x:1000:1000`; `Debian-exim` shell `/bin/false`; `nobody` UID/GID `65534`.
- **Dependencies:** Usernames/Uids/Gids must align with `/etc/shadow` and `/etc/group`.
- **Integration role:** Input target for `pwunconv`, which would normally pull password hashes from `/etc/shadow` back into `/etc/passwd`.
- **Risks:** Any username mismatch with `/etc/shadow` changes failure mode; account shells/homes are mostly inert here but can matter if tests execute account-aware helpers.
- **Study notes:** Confirm whether expected post-failure behavior includes no modification to this file.

### FILE: `sources/base-system/shadow/tests/failures/pwunconv/03_pwunconv_open_shadow_failure/config/etc/shadow`
- **Purpose:** Secure password database fixture and central object for this failure test.
- **Important symbols/config:** `root` has an MD5-style hash (`$1$...`); most system accounts are `*` locked; `Debian-exim` and `foo` are `!` (disabled); consistent aging fields.
- **Dependencies:** Must match `/etc/passwd` usernames exactly; accessed by `pwunconv` as source of password data.
- **Integration role:** The test scenario name indicates this file is expected to fail opening, so this content represents the “would-be” source data.
- **Risks:** Hash format assumptions (MD5 marker) may be legacy-sensitive; mismatches with `/etc/passwd` can blur whether failure is open-error vs data-error.
- **Study notes:** Inspect harness setup (permissions/path substitution/injected syscall failure) to see how “open shadow failure” is forced and what exit/status message is asserted.

