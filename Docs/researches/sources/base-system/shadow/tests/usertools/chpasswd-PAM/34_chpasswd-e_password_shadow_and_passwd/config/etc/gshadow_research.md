# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/34_chpasswd-e_password_shadow_and_passwd/config/etc/gshadow

Source group: `group-007679-eaab30172d5a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `config/etc/group`
**Purpose**  
Static group database fixture for the `chpasswd-PAM/34_chpasswd-e_password_shadow_and_passwd` test case. It supplies canonical group names and GIDs used to validate account database consistency during password-update behavior.

**Important symbols/configuration**  
- Format: `group_name:password_placeholder:GID:members`
- Mostly `x` in password field, indicating shadowed group passwords via `gshadow`.
- Key system groups included (`root`, `shadow`, `sudo`, `nogroup`, etc.) plus service groups (`www-data`, `Debian-exim`).

**Dependencies**  
- Must align with `etc/gshadow` entries (same group names).
- GIDs should match account primary groups referenced in `etc/passwd`.

**Integration role**  
Acts as baseline `/etc/group` input for test environment setup before invoking `chpasswd` logic.

**Risks**  
- Name/GID mismatch with `passwd` can cause test failures unrelated to password logic.
- Missing parallel entry in `gshadow` may trigger group database validation errors.

**Study notes**  
- Presence of Debian-style default groups suggests fixture emulates a Debian-like system state.
- No explicit group members listed; test focus is likely password/account-file semantics, not membership management.

---

## FILE: `config/etc/gshadow`
**Purpose**  
Companion secure group database fixture for `/etc/group`, used to model shadowed group password state in the same test scenario.

**Important symbols/configuration**  
- Format: `group_name:encrypted_or_lock:admins:members`
- Most groups use `*` (disabled/no usable group password).
- `crontab` and `Debian-exim` use `x`, indicating placeholder/different handling from `*`.

**Dependencies**  
- One-to-one group-name correspondence expected with `etc/group`.
- Semantics depend on libc/shadow tools reading both group files consistently.

**Integration role**  
Provides secure-group side of NSS-style account data so test execution sees realistic dual-file group configuration.

**Risks**  
- Divergence from `group` (missing or extra names) can break parsing/consistency checks.
- `*` vs `x` differences may influence edge-case behavior in tools that interpret lock markers strictly.

**Study notes**  
- This file is likely included for completeness even though `chpasswd` primarily targets user password stores.

---

## FILE: `config/etc/passwd`
**Purpose**  
Primary account database fixture containing user identities and login metadata; critical to testing whether `chpasswd -e` updates password location/field correctly.

**Important symbols/configuration**  
- Format: `user:passwd_field:UID:GID:GECOS:home:shell`
- `lp` has `oldpass` directly in passwd field (non-`x`), making it the key edge case.
- Most other users use `x`, implying password hashes are expected in `shadow`.
- Service/system users include non-login shells (`/bin/false`, `/bin/sh`) and typical system UIDs/GIDs.

**Dependencies**  
- UID/GID references depend on `etc/group`.
- Password policy/actual hashes depend on `etc/shadow`.
- PAM/NSS behavior in test harness determines how passwd vs shadow precedence is evaluated.

**Integration role**  
Defines target account records that `chpasswd` acts on; especially relevant for verifying migration/update behavior between `/etc/passwd` and `/etc/shadow`.

**Risks**  
- Plaintext-like token (`oldpass`) in passwd field can be interpreted differently across configs if shadow usage is toggled.
- Missing users in `shadow` for `x` entries would cause auth/pathology unrelated to test intent.

**Study notes**  
- The fixture intentionally mixes password storage styles (`x` and inline token) to probe compatibility behavior.

---

## FILE: `config/etc/shadow`
**Purpose**  
Secure password database fixture used with `/etc/passwd` to validate encrypted-password handling in `chpasswd -e` test flow.

**Important symbols/configuration**  
- Format: `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`
- `root` has an MD5-crypt hash (`$1$...`), indicating hashed password present.
- Most system users are locked with `*`.
- `Debian-exim` uses `!` (locked account marker).
- Aging fields are populated (`12977/12991`, `0`, `99999`, `7`), giving realistic policy defaults.

**Dependencies**  
- Users must correspond to passwd entries, especially those with `x` in passwd password field.
- Test semantics depend on shadow-utils parsing of lock markers and hash prefixes.

**Integration role**  
Provides the authoritative password hash store for shadowed accounts while test asserts behavior when passwd also has direct password content (`lp` case).

**Risks**  
- Algorithm-specific hash (`$1$` MD5) may be legacy; behavior can vary if build defaults/deprecations affect accepted schemes.
- Inconsistent lock marker handling (`*` vs `!`) may affect expected outcomes across environments.

**Study notes**  
- Combined with passwd fixture, this setup is suited to verify precedence and update target when encrypted input (`-e`) is supplied.

