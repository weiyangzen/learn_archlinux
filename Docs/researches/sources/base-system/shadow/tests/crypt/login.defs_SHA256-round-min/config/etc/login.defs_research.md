# Research: sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min/config/etc/login.defs

Source group: `group-005157-a5c749e28e50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min/config/etc/group`
- **Purpose:** Static `/etc/group` fixture for a shadow test environment.
- **Important symbols/configuration:** Defines standard system groups and fixed GIDs (`root:0`, `tty:5`, `sudo:27`, `users:100`, `nogroup:65534`, `crontab:101`, `Debian-exim:102`).
- **Dependencies:** Must stay consistent with [`passwd`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min/config/etc/passwd ) primary GIDs and tools that parse group DB (`login`, `su`, NSS/glibc, shadow utilities).
- **Integration role:** Provides deterministic group resolution during crypt/login.defs test execution.
- **Risks:** UID/GID mismatch with `passwd` can cause account/group lookup errors and false test failures.
- **Study notes:** No regular-user groups beyond base system; this is a minimal, service-account-oriented fixture.

### `sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min/config/etc/gshadow`
- **Purpose:** Companion secure group database fixture.
- **Important symbols/configuration:** Most entries use `*` (group password disabled); `crontab` and `Debian-exim` use `x`; admin/member lists are empty.
- **Dependencies:** Paired 1:1 with [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min/config/etc/group ); consumed by shadow/group-management tooling.
- **Integration role:** Ensures group security metadata exists so group operations behave like a real system image.
- **Risks:** Drift from `group` entries can break group admin/password operations in tests.
- **Study notes:** This file is mostly structural for completeness, not active group-password auth behavior.

### `sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min/config/etc/login.defs`
- **Purpose:** Core configuration under test for shadow/login behavior, especially password hashing policy.
- **Important symbols/configuration:**  
  - `ENCRYPT_METHOD SHA256`  
  - `SHA_CRYPT_MIN_ROUNDS 2000` (`SHA_CRYPT_MAX_ROUNDS` commented)  
  - Security/session defaults: `FAILLOG_ENAB yes`, `SYSLOG_SU_ENAB yes`, `TTYPERM 0600`, `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60`, `PASS_MAX_DAYS 99999`, `UID_MIN 1000`, `GID_MIN 100`.
- **Dependencies:** Shadow utilities (`passwd`, `chpasswd`, `useradd` family), PAM stack (many options marked PAM-obsoleted), syslog/fail logs.
- **Integration role:** Drives how new/updated password hashes should be generated in this test fixture; specifically the SHA-256 min-rounds path.
- **Risks:** PAM can override portions of behavior; test assumptions must match whether hashing comes from shadow config or PAM modules.
- **Study notes:** For SHA256-round-min validation, expected hash format should typically include SHA-256 id (`$5$`) and rounds metadata when explicitly set.

### `sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min/config/etc/passwd`
- **Purpose:** Account identity fixture (`/etc/passwd`) for test sandbox.
- **Important symbols/configuration:** System/service accounts only; `root` shell is `/bin/bash`; many service shells are `/bin/sh`; `Debian-exim` uses `/bin/false`; no normal user with UID >= `UID_MIN`.
- **Dependencies:** Must align with [`group`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min/config/etc/group ) and [`shadow`]( /home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min/config/etc/shadow ).
- **Integration role:** Supplies username/UID/GID/home/shell mapping for auth/account-management code paths under test.
- **Risks:** Inconsistencies with `shadow` entries or missing service users can invalidate auth-related test setup.
- **Study notes:** Fixture intentionally minimal; focus is crypt policy behavior, not interactive multi-user lifecycle.

### `sources/base-system/shadow/tests/crypt/login.defs_SHA256-round-min/config/etc/shadow`
- **Purpose:** Secure password/aging fixture for accounts.
- **Important symbols/configuration:**  
  - `root` has an actual hash: `$1$...` (MD5-crypt style identifier).  
  - Most service users are locked with `*`; `Debian-exim` is locked with `!`.  
  - Aging fields are mostly `:0:99999:7`.
- **Dependencies:** Parsed with `passwd` + `login.defs` policy by shadow tools; `crypt(3)` backend determines hash scheme handling.
- **Integration role:** Baseline state before password-change/hash-generation operations in SHA256-min-rounds tests.
- **Risks:** Existing `root` MD5-style hash can confuse interpretation if a test expects all stored hashes to already be SHA256; distinction between “existing hash” vs “newly generated hash” is critical.
- **Study notes:** Key check is likely post-operation hash output, not initial fixture hash format.

