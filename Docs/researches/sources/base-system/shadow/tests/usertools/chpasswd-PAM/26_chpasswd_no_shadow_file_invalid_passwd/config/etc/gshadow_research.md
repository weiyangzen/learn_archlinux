# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/26_chpasswd_no_shadow_file_invalid_passwd/config/etc/gshadow

Source group: `group-007647-eac40c1bf1be`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/26_chpasswd_no_shadow_file_invalid_passwd/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for a `chpasswd` + PAM test environment; defines system groups and GIDs used for account/group resolution.
- **Important symbols/config**:
  - Canonical low-ID system groups (`root`, `daemon`, `bin`, etc.) and service groups (`www-data`, `Debian-exim`).
  - `shadow:x:42:` group exists (relevant to shadow-file permission model).
  - `nogroup:x:65534:` matches `nobody`-style unprivileged mapping.
- **Dependencies**:
  - Must align with `/etc/passwd` primary GIDs.
  - Interacts with `/etc/gshadow` for secure group password/admin/member data.
- **Integration role**:
  - Provides stable group namespace for the test harness; ensures PAM/user tools resolve group IDs deterministically.
- **Risks / observations**:
  - Fixture drift risk if GIDs diverge from `/etc/passwd`.
  - Service/group entries present without members are normal, but test logic may assume exact ordering/content.
- **Study notes**:
  - Verify whether test asserts strict file content or only behavioral outcomes from `chpasswd`.

## File: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/26_chpasswd_no_shadow_file_invalid_passwd/config/etc/gshadow`

- **Purpose**: Secure group database fixture paired with `/etc/group`.
- **Important symbols/config**:
  - Most entries use `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x` in password field, unlike the others.
- **Dependencies**:
  - Name parity with `/etc/group` is required for consistency.
  - Parsed by shadow-aware group tools (`gpasswd`, libc/group resolution helpers).
- **Integration role**:
  - Ensures group-shadow layer exists for PAM/shadow tool behavior in this test scenario.
- **Risks / observations**:
  - Mixed `*` vs `x` semantics may be intentional edge coverage; could also be a legacy fixture artifact.
  - Empty admin/member lists across entries reduce complexity but may hide membership-related edge cases.
- **Study notes**:
  - Check neighboring test driver to see whether `gshadow` is actively used or only present for realism.

## File: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/26_chpasswd_no_shadow_file_invalid_passwd/config/etc/passwd`

- **Purpose**: Primary account database fixture for system/service users in the test sandbox.
- **Important symbols/config**:
  - Password field is `x` for all listed users, delegating password storage to `/etc/shadow`.
  - Includes `root`, standard system accounts, `nobody`, and `Debian-exim`.
  - Shells are mostly non-interactive/service-safe (`/bin/sh`, `/bin/false`).
- **Dependencies**:
  - Requires matching usernames in `/etc/shadow` when shadow mode is active.
  - Depends on `/etc/group` for valid primary GIDs.
- **Integration role**:
  - Core identity source that `chpasswd` updates/validates against during PAM-driven password changes.
- **Risks / observations**:
  - If `/etc/shadow` is missing while `passwd` still has `x`, authentication/update flows can fail (likely central to this test case name).
  - Any malformed passwd line would directly trigger parser/validation errors in user tools.
- **Study notes**:
  - Confirm whether the test intentionally removes or ignores `/etc/shadow` at runtime to create the “no shadow file” condition.

## File: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/26_chpasswd_no_shadow_file_invalid_passwd/config/etc/shadow`

- **Purpose**: Shadow password database fixture for the same account set as `/etc/passwd`.
- **Important symbols/config**:
  - `root` has an MD5-style hash (`$1$...`), others mostly locked with `*` or `!`.
  - Standard aging fields present (`lastchg:min:max:warn` pattern, mostly `12977:0:99999:7`).
  - `Debian-exim:!` indicates disabled login password.
- **Dependencies**:
  - Must stay synchronized with `/etc/passwd` usernames.
  - Used by PAM/shadow libraries during password validation and updates.
- **Integration role**:
  - Provides the shadow-backed password state that `chpasswd` would normally modify.
- **Risks / observations**:
  - MD5 hash format for `root` is weak/legacy by modern standards; acceptable for isolated tests but not production.
  - Test folder name suggests a no-shadow scenario, so this file may be a template that is later removed/invalidated by test logic.
- **Study notes**:
  - Inspect test script/setup steps to confirm when this file is present vs intentionally absent, since that changes interpretation of expected failures.

