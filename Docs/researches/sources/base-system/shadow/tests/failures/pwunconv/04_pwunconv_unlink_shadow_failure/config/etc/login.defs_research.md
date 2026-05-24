# Research: sources/base-system/shadow/tests/failures/pwunconv/04_pwunconv_unlink_shadow_failure/config/etc/login.defs

Source group: `group-005460-b08d35df5c17`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for `pwunconv` failure test case (`04_pwunconv_unlink_shadow_failure`).
- **Important symbols/config:**
  - Standard `name:x:GID:members` format with `x` meaning group password data is in `/etc/gshadow`.
  - Includes system groups (`root`, `daemon`, `shadow`, etc.) and test-relevant regular group `foo:x:1000:`.
  - `Debian-exim` at GID `102` aligns with service account in passwd/shadow fixtures.
- **Dependencies / integration role:**
  - Must stay consistent with `/etc/passwd` primary GIDs (`foo` -> `1000`, `Debian-exim` -> `102`).
  - Pairs with `/etc/gshadow` entries for same group names.
- **Risks:**
  - Any UID/GID mismatch with passwd fixture can make failures ambiguous (account parsing vs unlink failure).
  - Missing group entries for passwd primary GIDs can change test behavior.
- **Study notes:** This file is mostly identity consistency scaffolding; no direct unlink behavior logic.

### `config/etc/gshadow`
- **Purpose:** Secure group database fixture paired with `/etc/group`.
- **Important symbols/config:**
  - `name:passwd:admins:members` format.
  - Most entries use `*` (locked/unusable group password); `crontab` and `Debian-exim` use `x`.
  - Includes `foo:*::` to mirror test user’s group.
- **Dependencies / integration role:**
  - Name-for-name alignment with `/etc/group` is required.
  - Used when tools resolve group-password source separation (`group` vs `gshadow`).
- **Risks:**
  - Divergence from `/etc/group` can trigger unrelated validation/parsing failures.
  - Mixed `*`/`x` states may affect edge-path behavior in group tools if altered.
- **Study notes:** Primarily a consistency fixture; supports realistic system state during pwunconv-path testing.

### `config/etc/login.defs`
- **Purpose:** Global shadow-utils/login policy config fixture to provide deterministic defaults.
- **Important symbols/config:**
  - `MAIL_DIR /var/mail`, `ENV_SUPATH`, `ENV_PATH`.
  - Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
  - Account ID ranges: `UID_MIN 1000`, `UID_MAX 60000`, `GID_MIN 100`, `GID_MAX 60000`.
  - Operational flags: `USERGROUPS_ENAB yes`, `DEFAULT_HOME yes`, login/syslog toggles.
- **Dependencies / integration role:**
  - Consumed by shadow utilities as runtime policy; may influence account-management behavior around conversions.
  - Complements passwd/shadow fixtures by supplying expected defaults.
- **Risks:**
  - Editing unrelated policy keys may cause incidental behavior changes in tests.
  - Obsoleted/PAM-commented options indicate not all settings are active in modern PAM flows.
- **Study notes:** Large file, but only a subset is likely relevant to `pwunconv`; keep it stable to avoid confounding the targeted unlink-failure path.

### `config/etc/passwd`
- **Purpose:** Public account database fixture that `pwunconv` writes password hashes back into.
- **Important symbols/config:**
  - All users currently have `x` in field 2 (shadowed password model).
  - Includes standard system accounts plus test user `foo:x:1000:1000::/nonexistent:/bin/sh`.
  - `Debian-exim` has shell `/bin/false`; service-account style setup.
- **Dependencies / integration role:**
  - Username and UID/GID mappings must match `/etc/shadow` and `/etc/group`.
  - `pwunconv` behavior depends on this file being shadow-style pre-conversion.
- **Risks:**
  - Inconsistent account sets with shadow can trigger sync errors before unlink step.
  - Shell/home anomalies can affect unrelated account-tool checks if changed.
- **Study notes:** Key precondition file for `pwunconv`: starts with `x` placeholders to be replaced during unshadowing.

### `config/etc/shadow`
- **Purpose:** Secure password database fixture and focal file for the unlink-failure scenario.
- **Important symbols/config:**
  - `root` has an actual hash (`$1$...`), most system users are `*` (locked), `Debian-exim`/`foo` use `!` (disabled login).
  - Standard aging fields present (`lastchg:min:max:warn:inactive:expire`).
- **Dependencies / integration role:**
  - Must align user-for-user with `/etc/passwd`.
  - In `pwunconv`, this file is read to repopulate passwd password field, then removal (`unlink`) is attempted; this test targets that removal failure path.
- **Risks:**
  - Any malformed entry can shift failure earlier (parse/merge failure instead of unlink failure).
  - Real hash material in fixtures should be treated as test data only.
- **Study notes:** This is the most scenario-critical fixture: correctness here ensures the test isolates post-conversion shadow-file deletion failure.

