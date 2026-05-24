# Research: sources/base-system/shadow/tests/cktools/pwck/05_pwck_missing_field_passwd_keep/config/etc/gshadow

Source group: `group-004952-eaad61f2330b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/pwck/05_pwck_missing_field_passwd_keep/config/etc/group`
- **Purpose:** Test fixture for group database during a `pwck` scenario focused on passwd-field issues, not group corruption.
- **Important symbols/config:** Standard `group` format `name:password:GID:members`; most entries use `x` placeholder; includes `foo:x:1000:` to match test user/group ID.
- **Dependencies:** Must align with `gshadow` (same group names) and `passwd` (primary GIDs like `0`, `1`, `60`, `1000`).
- **Integration role:** Provides a mostly-valid baseline so `pwck` behavior can be attributed to the malformed passwd entry, not group mismatches.
- **Risks:** If group/gshadow drift, test may fail for the wrong reason (cross-file consistency error instead of passwd missing-field handling).
- **Study notes:** `foo` group exists and is structurally valid; this isolates the defect away from group syntax.

### `sources/base-system/shadow/tests/cktools/pwck/05_pwck_missing_field_passwd_keep/config/etc/gshadow`
- **Purpose:** Companion secure group database fixture for the same `pwck` test case.
- **Important symbols/config:** `gshadow` format `name:passwd:admins:members`; mostly `*` (locked/unused group password), with `crontab` and `Debian-exim` using `x`; `foo:*::` present.
- **Dependencies:** Should mirror `group` names exactly; mismatches would trigger separate consistency issues.
- **Integration role:** Keeps shadow-group layer coherent while passwd layer contains the intended malformed record.
- **Risks:** Any missing/extra group names versus `group` can mask the target condition.
- **Study notes:** Empty admin/member fields are intentional and valid for many system groups in fixtures.

### `sources/base-system/shadow/tests/cktools/pwck/05_pwck_missing_field_passwd_keep/config/etc/passwd`
- **Purpose:** Primary trigger file for this test; contains the intended missing-field condition.
- **Important symbols/config:** `passwd` format should be 7 fields (`name:pw:uid:gid:gecos:home:shell`). `foo:x:1000:1000::` is short (trailing field missing), making it the key malformed record.
- **Dependencies:** `foo` must match entries in `shadow` and group databases; other users (`root`, `daemon`, etc.) are conventional controls.
- **Integration role:** Drives expected `pwck` diagnostics for missing passwd fields while preserving account identity linkage.
- **Risks:** Parser behavior may vary between “empty field” vs “missing final field”; this exact colon count is the edge being exercised.
- **Study notes:** `foo` has empty gecos/home and absent shell field, which is distinct from explicitly empty shell (`...:::`).

### `sources/base-system/shadow/tests/cktools/pwck/05_pwck_missing_field_passwd_keep/config/etc/shadow`
- **Purpose:** Password-aging fixture paired with passwd users for consistency during the check.
- **Important symbols/config:** `shadow` format includes hash + aging fields; system accounts mostly `*`; `foo:!:` indicates locked password; aging values (e.g., `12977`, `99999`, `7`) are consistent-style test data.
- **Dependencies:** Usernames must match `passwd` exactly, including `foo`.
- **Integration role:** Ensures authentication metadata is present so test focus remains on passwd structural defect.
- **Risks:** Username mismatches or malformed aging fields would introduce secondary failures unrelated to “missing passwd field”.
- **Study notes:** `foo` is intentionally non-login (`!`) but still structurally represented in shadow, supporting isolated format validation of passwd.

