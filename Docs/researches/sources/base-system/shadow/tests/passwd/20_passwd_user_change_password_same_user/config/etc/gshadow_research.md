# Research: sources/base-system/shadow/tests/passwd/20_passwd_user_change_password_same_user/config/etc/gshadow

Source group: `group-006896-b0937e52ae79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/passwd/20_passwd_user_change_password_same_user/config/etc/group`
- **Purpose:** Group database fixture for a `passwd` test where a normal user (`foo`) changes their own password.
- **Important symbols/config:** Standard Debian-like system groups plus `foo:x:1000:`; password placeholder is `x` (actual group secrets in `gshadow`).
- **Dependencies:** Consumed via NSS `files` backend (`/etc/group`) and shadow tools expecting classic group format.
- **Integration role:** Provides primary GID mapping consistency with `passwd` (`foo` uses GID `1000` there).
- **Risks:** Assumes fixed distro-style group set/IDs; tests can become brittle if harness expects different baseline groups.
- **Study notes:** Verify cross-file invariant: each referenced GID/user in `passwd` has expected group presence (`foo` does, system users mostly align).

### `sources/base-system/shadow/tests/passwd/20_passwd_user_change_password_same_user/config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture for `/etc/group`.
- **Important symbols/config:** Most entries are `*` (no usable group password), while `crontab` and `Debian-exim` use `x`; `foo:*::`.
- **Dependencies:** Used by shadow-aware group utilities; format is `group:passwd:admins:members`.
- **Integration role:** Completes group security metadata so test environment looks like a real shadow-enabled system.
- **Risks:** Mixed markers (`*` vs `x`) may encode subtly different lock/placeholder semantics across tools.
- **Study notes:** Membership/admin lists are empty everywhere, so this test is not about supplementary group behavior.

### `sources/base-system/shadow/tests/passwd/20_passwd_user_change_password_same_user/config/etc/passwd`
- **Purpose:** Account identity fixture defining users and login shells/homes.
- **Important symbols/config:** Target user is `foo:x:1000:1000:::/bin/bash`; system users are mostly non-login shells; `x` means password is in `/etc/shadow`.
- **Dependencies:** Parsed by libc/NSS and `passwd` utility for UID/GID/account metadata.
- **Integration role:** Establishes `foo` as a regular local account eligible to run `passwd` on self.
- **Risks:** Environment assumptions (UID/GID layout, Debian service accounts) can affect portability of assertions.
- **Study notes:** In shadow-enabled flow, changing password should not modify this file, only corresponding `shadow` entry metadata.

### `sources/base-system/shadow/tests/passwd/20_passwd_user_change_password_same_user/config/etc/shadow`
- **Purpose:** Sensitive password-aging fixture and main mutation target for this test.
- **Important symbols/config:** `foo` and `root` have `$1$...` hashes (MD5-crypt style); many system accounts are locked with `*`; `Debian-exim` uses `!`; aging fields `lastchg:min:max:warn = 12977:0:99999:7`.
- **Dependencies:** Read/written by `passwd` and libshadow/pam stack in file-backed test harness.
- **Integration role:** Validates that same-user password change updates `foo`’s hash (and likely `lastchg`) while preserving unrelated accounts.
- **Risks:** Legacy hash format (`$1$`) is weak/deprecated in modern systems; date-based assertions can be timezone/clock sensitive.
- **Study notes:** Key verification points are atomic rewrite behavior, field preservation, and exact change scope to `foo` only.

