# Research: sources/base-system/shadow/tests/usertools/chpasswd/03_chpasswd_no_shadow_file/config/etc/login.defs

Source group: `group-007689-da60665f66f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/usertools/chpasswd/03_chpasswd_no_shadow_file/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd/03_chpasswd_no_shadow_file/config/etc/group)
- **Purpose:** Baseline `/etc/group` fixture for the `chpasswd` test environment, providing canonical system groups and fixed GIDs.
- **Important symbols/config:** Standard `name:x:GID:members` format; mostly empty member lists; includes common Debian-style groups (`sudo`, `shadow`, `nogroup`, `crontab`, `Debian-exim`).
- **Dependencies:** Paired with `/etc/passwd` (primary GID resolution) and `/etc/gshadow` (secure group metadata).
- **Integration role:** Lets shadow utilities resolve group ownership consistently while mutating password data in test runs.
- **Risks:** Fixture drift if test assumptions depend on specific GIDs or presence of distro-specific groups.
- **Study notes:** Compare group-name/GID continuity against passwd primary GIDs to catch identity-mapping edge cases.

### [sources/base-system/shadow/tests/usertools/chpasswd/03_chpasswd_no_shadow_file/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd/03_chpasswd_no_shadow_file/config/etc/gshadow)
- **Purpose:** Secure group database companion to `/etc/group` for the same test fixture.
- **Important symbols/config:** `group:passwd:admins:members`; most entries use `*` (locked/no group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Must stay aligned with `/etc/group` group names; consumed by group-management/shadow-aware tooling.
- **Integration role:** Ensures test rootfs has both public and secure group files, matching realistic shadow-utils behavior.
- **Risks:** Name mismatches with `/etc/group` can produce inconsistent group resolution paths in tools.
- **Study notes:** `*` vs `x` choices are useful for testing parser/behavior differences in locked vs shadow-referenced group secrets.

### [sources/base-system/shadow/tests/usertools/chpasswd/03_chpasswd_no_shadow_file/config/etc/login.defs](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd/03_chpasswd_no_shadow_file/config/etc/login.defs)
- **Purpose:** Global shadow/login policy fixture influencing password/account tool defaults.
- **Important symbols/config:** `ENCRYPT_METHOD DES`, `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`, UID/GID ranges, `ENV_PATH`/`ENV_SUPATH`, logging toggles.
- **Dependencies:** Read by shadow utilities (including `chpasswd` default behavior), with many auth/session behaviors delegated to PAM as comments note.
- **Integration role:** Establishes deterministic policy context for test execution; hashing/aging expectations may hinge on these defaults.
- **Risks:** Weak legacy hash default (`DES`) and Debian-specific commentary can make portability/expectation brittle across environments.
- **Study notes:** For this test family, verify whether `chpasswd` obeys `ENCRYPT_METHOD` here or is overridden by command flags/PAM settings.

### [sources/base-system/shadow/tests/usertools/chpasswd/03_chpasswd_no_shadow_file/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd/03_chpasswd_no_shadow_file/config/etc/passwd)
- **Purpose:** Account identity fixture (`/etc/passwd`) for system users in the test sandbox.
- **Important symbols/config:** Password field is `x` for all entries (shadow-backed), fixed UID/GID mappings, mostly non-login shells for service accounts, `root` uses `/bin/bash`.
- **Dependencies:** Requires `/etc/shadow` for actual password hashes; depends on `/etc/group` for primary/supplementary group semantics.
- **Integration role:** Provides target user records that `chpasswd` updates indirectly via shadow mechanisms.
- **Risks:** Missing many groups-as-users is normal but can confuse tests if they assume one-to-one user/group presence.
- **Study notes:** Focus on entries with interactive shells (`root`) vs locked/service accounts when interpreting password-change outcomes.

### [sources/base-system/shadow/tests/usertools/chpasswd/03_chpasswd_no_shadow_file/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/chpasswd/03_chpasswd_no_shadow_file/config/etc/shadow)
- **Purpose:** Secure password/aging fixture for accounts referenced in `/etc/passwd`.
- **Important symbols/config:** `root` has an MD5-style hash (`$1$...`), most service users are `*`-locked, `Debian-exim` is `!`-locked; aging fields set broadly (`0:99999:7` pattern).
- **Dependencies:** Coupled directly to `/etc/passwd` usernames; semantics influenced by `login.defs` and runtime PAM/shadow utility behavior.
- **Integration role:** Baseline credential store likely used as control input, even though the directory name suggests a “no shadow file” scenario at some test phase.
- **Risks:** If the harness deletes/renames this file mid-test, behavior depends on fallback logic in `chpasswd`; stale assumptions can hide regressions.
- **Study notes:** Track lock-marker semantics (`*` vs `!`) and whether test assertions distinguish “cannot authenticate” from “no shadow entry/file” conditions.

