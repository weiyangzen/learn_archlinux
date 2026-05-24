# Research: sources/base-system/shadow/tests/failures/pwunconv/01_pwunconv_passwd_rename_failure/config/etc/login.defs

Source group: `group-005451-6e80ba3cf97c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/pwunconv/01_pwunconv_passwd_rename_failure/config/etc/group`

**Purpose**
- Static group database fixture for a `pwunconv` failure-path test (`passwd` rename failure scenario).

**Important symbols / configuration**
- Standard system groups (`root`, `daemon`, `sudo`, etc.) with conventional low GIDs.
- `foo:x:1000:foo` adds a non-system user/group pair and member list entry.
- `shadow:x:42:` present, matching classic shadow-utils layouts.

**Dependencies**
- Must align with `passwd` primary GIDs and `gshadow` group names.
- Parsed by shadow-utils NSS-compatible file readers during test execution.

**Integration role**
- Provides baseline `/etc/group` state so `pwunconv` can run with realistic account/group topology.

**Risks**
- Any mismatch with `gshadow`/`passwd` (missing group names, wrong GIDs) can fail the test for the wrong reason.
- Distribution-specific assumptions (Debian-like group set) may reduce portability of fixture expectations.

**Study notes**
- `foo` is the key synthetic identity likely used to verify non-system account handling in failure paths.

---

## FILE: `sources/base-system/shadow/tests/failures/pwunconv/01_pwunconv_passwd_rename_failure/config/etc/gshadow`

**Purpose**
- Shadowed group-password fixture paired with `group` for the same `pwunconv` failure test.

**Important symbols / configuration**
- Most entries use `*` (locked/no group password).
- `crontab:x::` and `Debian-exim:x::` use `x` marker style.
- `foo:*::foo` mirrors membership in `group`.

**Dependencies**
- Name-for-name consistency required with `/etc/group`.
- Consumed by shadow-utils group handling, even if `pwunconv` mainly targets passwd/shadow.

**Integration role**
- Completes realistic `/etc` identity state so test environment resembles a full shadow-enabled system.

**Risks**
- Inconsistencies with `/etc/group` can produce incidental parse/validation errors unrelated to rename-failure logic.

**Study notes**
- Presence of mixed password markers (`*`, `x`) is useful for robustness of parser behavior under heterogeneous fixtures.

---

## FILE: `sources/base-system/shadow/tests/failures/pwunconv/01_pwunconv_passwd_rename_failure/config/etc/login.defs`

**Purpose**
- Global shadow-utils/login defaults fixture used by tools during test runs.

**Important symbols / configuration**
- Account ranges: `UID_MIN 1000`, `GID_MIN 100`.
- Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_WARN_AGE 7`.
- Environment defaults: `ENV_SUPATH`, `ENV_PATH`.
- Behavior toggles: `USERGROUPS_ENAB yes`, `DEFAULT_HOME yes`, logging toggles.

**Dependencies**
- Read by shadow utilities (including conversion/account tools) for defaults and policy behavior.
- Interacts indirectly with PAM/system defaults, though many fields are marked obsolete-by-PAM.

**Integration role**
- Stabilizes tool behavior in test harness so failure outcome is attributable to targeted rename path, not missing defaults.

**Risks**
- Obsolete or PAM-overridden keys may be ignored depending on build/runtime config.
- Fixture drift from current upstream defaults can change warnings/noise in tests.

**Study notes**
- This is largely a canonical Debian-style template; likely included to avoid undefined-config behavior rather than to drive the specific failure.

---

## FILE: `sources/base-system/shadow/tests/failures/pwunconv/01_pwunconv_passwd_rename_failure/config/etc/passwd`

**Purpose**
- Primary account database input for `pwunconv` rename-failure scenario.

**Important symbols / configuration**
- Password field is `x` for all entries, indicating shadowed passwords.
- Contains standard system users plus `foo:x:1000:1000::/home/foo:/bin/false`.
- `Debian-exim` and `foo` use `/bin/false` shells, helpful for service/test identities.

**Dependencies**
- Must align with `/etc/shadow` usernames for `pwunconv` merge/back-conversion.
- GIDs must correspond to `/etc/group`.

**Integration role**
- Core file likely rewritten by `pwunconv`; this test targets failure when renaming updated `passwd`.

**Risks**
- Any username mismatch with `shadow` can cause conversion failure before rename step.
- `nobody` user exists while group file uses `nogroup` naming convention; valid but easy to mishandle in naive checks.

**Study notes**
- `foo` is likely the verification anchor for user-level transformation effects in expected outputs.

---

## FILE: `sources/base-system/shadow/tests/failures/pwunconv/01_pwunconv_passwd_rename_failure/config/etc/shadow`

**Purpose**
- Shadow password database paired with `passwd` for `pwunconv` processing.

**Important symbols / configuration**
- `root` has an actual hashed password (`$1$...`, MD5-crypt style).
- Most system accounts are `*` (disabled), while `Debian-exim` and `foo` are `!` (locked).
- Aging fields are populated consistently (`:12977:0:99999:7:::` pattern).

**Dependencies**
- One-to-one username mapping with `/etc/passwd` is required by `pwunconv`.
- Tool behavior may reference `login.defs` defaults when reconstructing passwd fields.

**Integration role**
- Source of password hashes/lock markers that `pwunconv` would move back into `/etc/passwd` before attempted rename.

**Risks**
- Hash/lock marker semantics (`*` vs `!`) can affect expected converted passwd output.
- Legacy hash format in fixture can trigger policy warnings in stricter environments.

**Study notes**
- Since this case is specifically `passwd_rename_failure`, correctness here ensures failures are attributable to filesystem/atomic-replace stage, not shadow content parsing.

