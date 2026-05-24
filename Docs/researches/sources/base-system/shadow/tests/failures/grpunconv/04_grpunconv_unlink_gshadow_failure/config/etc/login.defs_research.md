# Research: sources/base-system/shadow/tests/failures/grpunconv/04_grpunconv_unlink_gshadow_failure/config/etc/login.defs

Source group: `group-005369-51524ab8cf70`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/grpunconv/04_grpunconv_unlink_gshadow_failure/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `grpunconv` failure test case where cleanup of `/etc/gshadow` is expected to fail.
- **Important symbols/config:** Standard Debian-like system groups plus test user group `foo:x:1000:`; second field is mostly `x` (shadowed group passwords), GID map includes system range and regular-user range.
- **Dependencies:** Must stay aligned with `passwd` primary GIDs and with `gshadow` group-name coverage.
- **Integration role:** Acts as the public group database that `grpunconv` may rewrite/populate from `gshadow` before attempting to remove `gshadow`.
- **Risks:** Any mismatch of group names/GIDs vs other fixtures can invalidate failure attribution (test may fail for consistency reasons instead of unlink behavior).
- **Study notes:** `crontab` and `Debian-exim` use `x` here while corresponding `gshadow` entries use explicit lock markers, useful for checking merge semantics.

## `sources/base-system/shadow/tests/failures/grpunconv/04_grpunconv_unlink_gshadow_failure/config/etc/gshadow`
- **Purpose:** Shadow group database fixture that `grpunconv` consumes.
- **Important symbols/config:** Format `group:password:admins:members`; most passwords are `*` (locked/unused), while `crontab` and `Debian-exim` are `x`; admin/member lists are empty throughout.
- **Dependencies:** Names must mirror `/etc/group`; behavior under test assumes this file exists and is readable/writable up to the final unlink step.
- **Integration role:** Input source for `grpunconv` conversion; after conversion the tool typically attempts to remove this file, which is the targeted failure point in this case.
- **Risks:** If permissions or content become abnormal, test could shift from “unlink failure” to parse/validation failure.
- **Study notes:** Uniform empty admin/member fields isolates password-field handling from membership-merge complexity.

## `sources/base-system/shadow/tests/failures/grpunconv/04_grpunconv_unlink_gshadow_failure/config/etc/login.defs`
- **Purpose:** Full `login.defs` fixture providing deterministic defaults for shadow utilities in test environment.
- **Important symbols/config:** `MAIL_DIR`, `UID_MIN/MAX`, `GID_MIN/MAX`, `PASS_MAX_DAYS`, `PASS_MIN_DAYS`, `PASS_WARN_AGE`, `USERGROUPS_ENAB`, logging toggles, `ENV_PATH`/`ENV_SUPATH`.
- **Dependencies:** Parsed by shadow tools; interacts conceptually with PAM, but many options are documented as PAM-obsoleted.
- **Integration role:** Stabilizes tool behavior so the test focuses on `grpunconv` file-operation failure rather than environment drift.
- **Risks:** Large config surface can introduce accidental coupling if a utility behavior changes with defaults; obsolete keys may trigger warnings in newer versions.
- **Study notes:** This is mostly stock Debian-era content; for this test, critical value is not one specific key but having a valid, parseable policy file.

## `sources/base-system/shadow/tests/failures/grpunconv/04_grpunconv_unlink_gshadow_failure/config/etc/passwd`
- **Purpose:** User account fixture paired with group/shadow data.
- **Important symbols/config:** System accounts plus `foo:x:1000:1000::/nonexistent:/bin/sh`; primary GIDs map into `/etc/group`; `Debian-exim` shell is `/bin/false`.
- **Dependencies:** Must be coherent with `/etc/group` and `/etc/shadow` usernames and IDs.
- **Integration role:** Provides account context for shadow tool runs in test sandbox; prevents unrelated account-resolution errors.
- **Risks:** Inconsistencies (missing user/group pairs) could cause ancillary failures masking the intended unlink failure.
- **Study notes:** Presence of both interactive and non-login shells helps keep fixture realistic without adding extra test-specific logic.

## `sources/base-system/shadow/tests/failures/grpunconv/04_grpunconv_unlink_gshadow_failure/config/etc/shadow`
- **Purpose:** Password-shadow fixture for user accounts.
- **Important symbols/config:** Root has a hash; most system users are `*`; `Debian-exim` and `foo` use `!`; aging fields are populated (`lastchg:min:max:warn`).
- **Dependencies:** Usernames must match `/etc/passwd`; toolchain must accept historical day counts.
- **Integration role:** Completes NSS/shadow state so utilities run in a realistic secured-account setup while group-conversion behavior is tested.
- **Risks:** Real hash material in fixtures can be sensitive in some contexts; stale format assumptions may break on strict parsers.
- **Study notes:** Lock-marker diversity (`*` vs `!`) is useful when checking that unrelated auth-state handling does not interfere with `grpunconv` failure-path assertions.

