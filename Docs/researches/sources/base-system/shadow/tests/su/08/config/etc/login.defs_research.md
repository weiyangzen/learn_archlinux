# Research: sources/base-system/shadow/tests/su/08/config/etc/login.defs

Source group: `group-006961-2530768b9474`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/su/08/config/etc/group`
- **Purpose:** Group database fixture for `su` test case `08`; defines baseline system groups plus test-specific principals.
- **Important symbols/config:** Standard low GID system groups, `nogroup` (65534), `myuser` group with GID `424242`.
- **Dependencies:** Must align with `passwd` primary GIDs and `gshadow` group names.
- **Integration role:** Provides group resolution context when `su` evaluates target account environment/permissions.
- **Risks:** Any name/GID mismatch with `passwd`/`gshadow` can change behavior in NSS/group lookup and invalidate test intent.
- **Study notes:** Fixture looks Debian-like with a high custom test UID/GID range to avoid collisions.

### `sources/base-system/shadow/tests/su/08/config/etc/gshadow`
- **Purpose:** Secure group-shadow fixture paired with `group`.
- **Important symbols/config:** Most entries use `*` (locked/no group password use); `crontab`, `Debian-exim`, `myuser` use `x` in password field.
- **Dependencies:** One-to-one name correspondence expected with `group`.
- **Integration role:** Exercises how tooling behaves when `/etc/group` and `/etc/gshadow` both exist with mixed password markers.
- **Risks:** Nonstandard/ambiguous markers like `x` in gshadow password field may be parser-sensitive across implementations.
- **Study notes:** Empty admin/member lists across all groups keep focus on account-switch/auth logic rather than supplementary group membership.

### `sources/base-system/shadow/tests/su/08/config/etc/login.defs`
- **Purpose:** Shadow/login policy fixture controlling `su`-relevant defaults.
- **Important symbols/config:** `SYSLOG_SU_ENAB yes`, `SYSLOG_SG_ENAB yes`, `SU_NAME su`, `ENV_SUPATH`, `ENV_PATH`, `TTYGROUP tty`, `TTYPERM 0600`, password aging defaults, UID/GID ranges.
- **Dependencies:** Consumed by shadow utilities (`su`, `login`, account tools), with many settings explicitly noted as PAM-overridden.
- **Integration role:** Defines expected baseline behavior for logging, environment path handling, and fallback auth policy during the test.
- **Risks:** Runtime differences if PAM config overrides `login.defs` semantics; fixture may not fully control behavior on all systems.
- **Study notes:** Comments indicate Debian-oriented defaults and explicit deprecation/obsolescence boundaries.

### `sources/base-system/shadow/tests/su/08/config/etc/passwd`
- **Purpose:** Account database fixture for target/source users in `su` test.
- **Important symbols/config:** `root` shell `/bin/bash`; `myuser` UID/GID `424242` with `/bin/sh`; `testsuite` UID/GID `424243` has empty password field and `/bin/bash`; many service accounts.
- **Dependencies:** UID/GID mapping relies on `group`; password auth path depends on `shadow`.
- **Integration role:** Supplies account identities and shells used by `su` for user switching scenarios.
- **Risks:** `testsuite` exists in `passwd` but not in `shadow`; behavior depends on system policy for shadow-required auth and empty passwd field handling.
- **Study notes:** Test data appears intentionally crafted to mix normal, locked service, and edge-case interactive accounts.

### `sources/base-system/shadow/tests/su/08/config/etc/shadow`
- **Purpose:** Password-shadow fixture with hashed/locked credentials for auth behavior.
- **Important symbols/config:** `root` and `myuser` have MD5-crypt style hashes (`$1$...`), most service users are `*`-locked, `Debian-exim` is `!`-locked; no `testsuite` entry.
- **Dependencies:** Must correspond to `passwd` usernames for shadow-backed authentication.
- **Integration role:** Central to `su` credential validation paths and lock-state handling in this test case.
- **Risks:** Legacy hash type (MD5-crypt) may be disabled in stricter environments; missing `testsuite` shadow entry can trigger fallback/failure paths depending on build/runtime config.
- **Study notes:** Mixed lock markers (`*` vs `!`) likely help cover different non-login account states.

