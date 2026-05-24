# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/07_chpasswd_usage_bad_option/config/etc/gshadow

Source group: `group-007583-fca22cde364e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `config/etc/group`
- **Purpose**: Static `/etc/group` fixture for the `chpasswd-PAM/07_chpasswd_usage_bad_option` test case, providing a realistic Debian-like group database.
- **Important symbols/config**:
  - Format: `group_name:password_placeholder:GID:members`.
  - Mostly `x` in password field (shadowed group passwords in `gshadow`).
  - System and service groups (`root`, `daemon`, `sudo`, `www-data`, `crontab`, `Debian-exim`, etc.) with fixed GIDs.
- **Dependencies**:
  - Must align with `gshadow` group names.
  - GIDs should correspond to primary GIDs referenced in `passwd`.
- **Integration role**:
  - Supplies group resolution context when `chpasswd`/PAM test harness initializes NSS-like local files.
  - Helps ensure failures in this test are from bad CLI option handling, not missing group metadata.
- **Risks**:
  - Fixture drift (name/GID mismatch with `passwd`/`gshadow`) can cause unrelated lookup errors.
  - Legacy/service-specific groups can make portability assumptions implicit.
- **Study notes**:
  - Note presence of extra groups without matching users in `passwd`; typical in distro base images and usually intentional.

### FILE: `config/etc/gshadow`
- **Purpose**: Shadowed group-password companion to `group`, used by tools expecting secure group metadata.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Most entries `*` (group password disabled); `crontab` and `Debian-exim` use `x`.
- **Dependencies**:
  - Group name set should mirror `/etc/group`.
  - Password-field conventions must be compatible with shadow suite parsing.
- **Integration role**:
  - Completes account database realism for PAM/shadow code paths even if test target is option-usage error handling.
- **Risks**:
  - Divergence from `/etc/group` may trigger parse/consistency issues before intended test assertion.
  - Mixed `*`/`x` semantics may confuse readers if not documented in test design.
- **Study notes**:
  - In fixtures, `*` commonly means no valid group password; focus is structural validity, not authentication usability.

### FILE: `config/etc/passwd`
- **Purpose**: User account fixture backing the test environment for `chpasswd` behavior.
- **Important symbols/config**:
  - Format: `user:x:UID:GID:GECOS:home:shell`.
  - `x` indicates password stored in `/etc/shadow`.
  - Includes core system users and service user `Debian-exim`; shells mostly `/bin/sh`, with `/bin/false` for service account.
- **Dependencies**:
  - Usernames must match entries in `/etc/shadow`.
  - Primary GIDs should exist in `/etc/group`.
- **Integration role**:
  - Provides target identity records that `chpasswd` would operate against if argument parsing proceeds.
  - Ensures test harness has deterministic UID/GID/user existence state.
- **Risks**:
  - Missing users expected by test inputs would change failure mode from “bad option” to “unknown user”.
  - Hardcoded distro-style accounts may hide assumptions in cross-platform test execution.
- **Study notes**:
  - `nobody` and service users are included, signaling this fixture is closer to a mini real system snapshot than minimal synthetic data.

### FILE: `config/etc/shadow`
- **Purpose**: Password-aging and hash fixture for accounts in `passwd`, used by shadow/PAM-aware tooling.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an MD5-crypt style hash (`$1$...`), many others `*` (locked/no login), `Debian-exim` uses `!` (locked).
  - Aging values (`12977`, `12991`, `0`, `99999`, `7`) are fixed fixture constants.
- **Dependencies**:
  - Username parity with `/etc/passwd`.
  - Parsing expectations from shadow library/PAM modules.
- **Integration role**:
  - Enables full shadow stack initialization so test isolates CLI usage error behavior of `chpasswd`.
- **Risks**:
  - Weak/legacy hash format in fixture can be flagged by modern policy checks if reused outside test context.
  - Date/aging constants are old and synthetic; tests that interpret “current age” could become brittle.
- **Study notes**:
  - For this specific “bad option” case, hashes likely should not be mutated; fixture is mostly precondition data for parser/runtime setup.

