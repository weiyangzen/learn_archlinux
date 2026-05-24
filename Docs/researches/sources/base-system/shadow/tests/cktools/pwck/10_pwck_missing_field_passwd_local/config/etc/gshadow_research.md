# Research: sources/base-system/shadow/tests/cktools/pwck/10_pwck_missing_field_passwd_local/config/etc/gshadow

Source group: `group-004965-ceb1e779cfb8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/cktools/pwck/10_pwck_missing_field_passwd_local/config/etc/group`

- **Purpose:** Test fixture for local group database used during a `pwck` scenario named “missing field passwd local.”
- **Important symbols/configuration:**
  - Standard `/etc/group` format: `group:passwd:GID:members`.
  - Mostly system groups with fixed low GIDs, plus `foo:x:1000:` to match test user/group id `1000`.
  - Empty member lists everywhere.
- **Dependencies & integration role:**
  - Cross-referenced by `/etc/passwd` primary GID values.
  - Kept aligned with `gshadow` entries (same group names).
- **Risks/notes:**
  - If group names/GIDs drift from `passwd`/`gshadow`, checks may fail for reasons unrelated to the intended missing-passwd-field case.
  - Empty member lists avoid extra noise in validation.

## FILE: `sources/base-system/shadow/tests/cktools/pwck/10_pwck_missing_field_passwd_local/config/etc/gshadow`

- **Purpose:** Companion secure group file for the same fixture.
- **Important symbols/configuration:**
  - `/etc/gshadow` format: `group:passwd:admins:members`.
  - Most entries use `*` (not usable for direct group password auth).
  - `crontab` and `Debian-exim` use `x`, signaling linkage/placeholder style different from `*`.
  - `foo:*::` exists to mirror `group` entry.
- **Dependencies & integration role:**
  - Must stay name-aligned with `/etc/group`.
  - Supports consistency checks in account/group tooling runs.
- **Risks/notes:**
  - Mixed `*` vs `x` values are intentional fixture detail; changing them may alter expected diagnostics.

## FILE: `sources/base-system/shadow/tests/cktools/pwck/10_pwck_missing_field_passwd_local/config/etc/passwd`

- **Purpose:** Primary trigger file for this test case.
- **Important symbols/configuration:**
  - Standard `/etc/passwd` fields expected: `name:passwd:UID:GID:GECOS:home:shell`.
  - Test user line is `foo:x:1000:1000::` and is **missing the final shell field**.
  - `foo` still has UID/GID mapping to `group`/`shadow`.
- **Dependencies & integration role:**
  - `pwck` validates structure and cross-file coherence with `/etc/shadow` (same usernames).
  - GID values depend on `/etc/group`.
- **Risks/notes:**
  - This malformed terminal field is the focal defect; other rows are normal baseline accounts to isolate behavior.
  - Any additional malformed row would reduce test specificity.

## FILE: `sources/base-system/shadow/tests/cktools/pwck/10_pwck_missing_field_passwd_local/config/etc/shadow`

- **Purpose:** Password-aging/auth companion file for users in the fixture.
- **Important symbols/configuration:**
  - `/etc/shadow` format: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has a hash; most system users use `*`; `foo` uses `!` (locked).
  - Aging fields are consistent (`12977/12991`, `0`, `99999`, `7` style values).
- **Dependencies & integration role:**
  - Username set mirrors `/etc/passwd`, including `foo`.
  - Allows `pwck` to focus on passwd structural error instead of missing shadow entry.
- **Risks/notes:**
  - If `foo` were absent here, failures could shift to account-shadow mismatch instead of missing passwd field parsing.

