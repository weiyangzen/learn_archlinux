# Research: sources/base-system/shadow/tests/usertools/useradd/15_useradd_usage-e_no_shadow_file/config/etc/gshadow

Source group: `group-007754-f64532df562d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/15_useradd_usage-e_no_shadow_file/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for a `useradd` usertools test scenario; provides deterministic GID/name mapping for system and service groups.
- **Important symbols/config**:
  - Standard low-numbered system groups (`root`, `daemon`, `bin`, etc.).
  - Service/admin groups (`sudo`, `www-data`, `crontab`, `Debian-exim`).
  - `users:x:100:` and `nogroup:x:65534:` provide common default/fallback group anchors.
- **Dependencies**:
  - Must align with `/etc/passwd` primary GIDs.
  - Must align with `/etc/gshadow` group-name list.
- **Integration role**: Acts as identity database input used by `useradd` during account/group resolution in this test case.
- **Risks**:
  - Drift vs `passwd`/`gshadow` can cause failures unrelated to the target behavior.
  - Hardcoded distro-style IDs may behave differently on non-Debian assumptions if test logic expects exact IDs.
- **Study notes**: No member lists are populated; test emphasis appears to be structural presence and ID mapping, not supplementary membership behavior.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/15_useradd_usage-e_no_shadow_file/config/etc/gshadow`

- **Purpose**: Companion secure-group fixture for `/etc/group`, supplying shadow-group records for the same group set.
- **Important symbols/config**:
  - Most entries use `*` (locked/no valid group password).
  - `crontab` and `Debian-exim` use `x` in password field, distinct from `*`.
  - Empty admin/member fields throughout (`::`).
- **Dependencies**:
  - One-to-one name correspondence with `/etc/group`.
  - Parsed by shadow utilities when shadow-group support is active.
- **Integration role**: Ensures group-shadow file existence/format is controlled so `useradd` test behavior is attributable to the intended condition.
- **Risks**:
  - Any mismatch with `/etc/group` names can trigger parser/consistency errors.
  - Mixed `*` vs `x` markers may matter if test scripts assert exact lock semantics.
- **Study notes**: Fixture is minimalistic; it avoids membership complexity and keeps focus on account creation logic.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/15_useradd_usage-e_no_shadow_file/config/etc/passwd`

- **Purpose**: Baseline `/etc/passwd` fixture defining existing users before running the `useradd` test.
- **Important symbols/config**:
  - Contains root and typical system/service accounts only; no regular human user.
  - Uses standard shell patterns (`/bin/sh`, `/bin/false`, `/bin/sync`), and service homes.
  - UID/GID alignment examples: `root 0:0`, `www-data 33:33`, `nobody 65534:65534`, `Debian-exim 102:102`.
- **Dependencies**:
  - Primary GIDs must exist in `/etc/group`.
  - Usernames must match `/etc/shadow` entries.
- **Integration role**: Provides pre-existing account namespace so `useradd` can validate uniqueness, choose IDs, and apply defaults.
- **Risks**:
  - Inconsistent UID/GID/name cross-file data can cause setup failure before the targeted test path.
  - Legacy-style system accounts may encode assumptions about allocator ranges.
- **Study notes**: Comment/gecos fields are mostly simple; fixture is tuned for deterministic account database state, not realism depth.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/15_useradd_usage-e_no_shadow_file/config/etc/shadow`

- **Purpose**: Baseline `/etc/shadow` fixture with password-aging data for users listed in `/etc/passwd`.
- **Important symbols/config**:
  - `root` has a hashed password; most other accounts are locked with `*`.
  - `Debian-exim` uses `!` lock marker.
  - Uniform aging fields are mostly `12977/12991:0:99999:7`.
- **Dependencies**:
  - Username one-to-one match with `/etc/passwd`.
  - Shadow-aware `useradd`/libshadow parsing behavior depends on this file’s presence and format.
- **Integration role**: Controls shadow-password state so test behavior can isolate a specific edge case (path name suggests “no shadow file”, likely manipulated during test execution).
- **Risks**:
  - If this file is unexpectedly present/absent relative to test steps, results may be ambiguous.
  - Marker differences (`*` vs `!` vs hash) can influence lock-state assertions.
- **Study notes**: Given the case name includes `no_shadow_file` but a shadow fixture exists, likely workflow is “start from full config, then remove/rename shadow in test script”; confirm in the corresponding test driver before drawing behavioral conclusions.

