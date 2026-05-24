# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/29_chpasswd-e_no_shadow_entry/data/passwd

Source group: `group-007661-c0139cb8d1d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/29_chpasswd-e_no_shadow_entry/data/passwd`

- **Purpose**: Test fixture for the account database (`/etc/passwd`-style) used by the `chpasswd` PAM test case `29_chpasswd-e_no_shadow_entry`.
- **Important symbols/configuration**:
  - Standard 7-field `passwd` format: `name:passwd:uid:gid:gecos:home:shell`.
  - Password field is `x` for all users, meaning password hashes are expected in `shadow`.
  - Contains system-style users plus `nobody` and `Debian-exim`; includes `lp` user that is likely relevant to password-update scenarios.
- **Dependencies**:
  - Paired with the matching `data/shadow` file for real password state.
  - Consumed by shadow test harness and `chpasswd`/PAM code paths.
- **Integration role**:
  - Provides the authoritative user list for lookup and identity matching during the test.
  - Establishes whether a target account exists in `passwd` even if shadow handling fails.
- **Risks / edge cases**:
  - If username set differs from `shadow`, behavior shifts from password-update to account-missing paths.
  - Unusual shells (`/bin/false`, `/bin/sync`) are benign here but can affect unrelated login-based tests if reused.
- **Study notes**:
  - For this test name (“no_shadow_entry”), compare this file’s user list against `shadow` during runtime setup to identify which account is intentionally missing/invalid in the effective test state.

### FILE: `sources/base-system/shadow/tests/usertools/chpasswd-PAM/29_chpasswd-e_no_shadow_entry/data/shadow`

- **Purpose**: Shadow password fixture (`/etc/shadow`-style) paired with the above `passwd` fixture for the same `chpasswd -e` PAM test.
- **Important symbols/configuration**:
  - Standard 9-field `shadow` format: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - Mixed password markers:
    - `*` and `!` for locked/non-login accounts.
    - Real hash for `root` (`$1$...`, MD5-crypt style).
    - Literal test values (`test`, `test2`) for `nobody`/`lp`.
  - `@TODAY@` placeholder indicates harness-time substitution for current day count.
- **Dependencies**:
  - Must align with usernames in `data/passwd`.
  - Depends on test harness token replacement (`@TODAY@`) before execution.
  - Exercised through PAM-backed `chpasswd -e` behavior.
- **Integration role**:
  - Drives password-update and validation behavior for encrypted-input mode (`-e`).
  - Supplies aging metadata used by shadow library logic, even when password update is the primary focus.
- **Risks / edge cases**:
  - Placeholder replacement failure (`@TODAY@`) can cause parse or aging-related failures unrelated to core test intent.
  - Presence/order of entries (e.g., `lp` at end) can expose code that incorrectly assumes sorted/grouped records.
  - Test strings (`test`, `test2`) are likely non-crypt hashes; if strict hash validation is enabled in some path, outcomes may differ.
- **Study notes**:
  - The provided snapshot alone does not conclusively show which user lacks a shadow entry in the *effective* test state; check surrounding test driver/setup files for pre-run mutations or update input payloads.

