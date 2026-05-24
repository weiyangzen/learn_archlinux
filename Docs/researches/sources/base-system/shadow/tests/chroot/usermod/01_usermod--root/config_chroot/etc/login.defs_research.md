# Research: sources/base-system/shadow/tests/chroot/usermod/01_usermod--root/config_chroot/etc/login.defs

Source group: `group-004780-f76f11440b92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chroot/usermod/01_usermod--root/config_chroot/etc/group`
- **Purpose:** Static group database fixture for a `usermod --root` chroot test environment.
- **Important symbols/config:** Standard system groups plus `myuser:x:424242:`; `users` is GID 100; `nogroup` is 65534.
- **Dependencies:** Must align with GIDs referenced in `passwd` and group security metadata in `gshadow`.
- **Integration role:** Provides authoritative group-name↔GID mapping when `usermod` resolves primary/supplementary groups inside the chroot.
- **Risks:** Any mismatch with `passwd`/`gshadow` can cause false test failures or mask real behavior; high custom GID `424242` tests non-default ID handling.
- **Study notes:** This fixture is Debian-like and intentionally broad, likely to test behavior against realistic preexisting system state.

### `sources/base-system/shadow/tests/chroot/usermod/01_usermod--root/config_chroot/etc/gshadow`
- **Purpose:** Shadowed group security file paired with `group`.
- **Important symbols/config:** Most entries use `*` (locked/no group password); `crontab`, `Debian-exim`, `myuser` use `x`; no explicit admins/members listed.
- **Dependencies:** One-to-one group name coverage should match `group`.
- **Integration role:** Lets shadow tools read/write group security metadata consistently during account/group modifications.
- **Risks:** Divergence from `group` can trigger parse/update failures; `x` vs `*` semantics may matter for specific group-password logic paths.
- **Study notes:** Sparse member/admin fields simplify tests by isolating group identity rather than membership mutation behavior.

### `sources/base-system/shadow/tests/chroot/usermod/01_usermod--root/config_chroot/etc/login.defs`
- **Purpose:** Policy/config fixture for shadow/login utilities in chroot.
- **Important symbols/config:**  
  - `MAIL_DIR /var/mail`  
  - `ENV_SUPATH` and `ENV_PATH` defined  
  - `UID_MIN/GID_MIN 1000`, max 60000  
  - `UMASK 022`, password aging defaults (`PASS_MAX_DAYS 99999`, etc.)  
  - `USERGROUPS_ENAB yes`, `DEFAULT_HOME yes`
- **Dependencies:** Consumed by shadow tools (especially account creation/modification paths) and partially by PAM-era stack expectations.
- **Integration role:** Provides deterministic defaults so tests don’t depend on host `/etc/login.defs`.
- **Risks:** Many options are PAM-obsoleted; tests must avoid assuming these knobs control PAM behavior. If tool behavior changed across shadow versions, fixture expectations may drift.
- **Study notes:** File is mostly stock Debian-style comments plus key required vars; likely included for completeness and parser stability.

### `sources/base-system/shadow/tests/chroot/usermod/01_usermod--root/config_chroot/etc/passwd`
- **Purpose:** User account database fixture for chrooted `usermod` test.
- **Important symbols/config:**  
  - `myuser:x:424242:424242::/home/:/bin/sh` (primary test subject candidate)  
  - `testsuite::424243:424243::/home:/bin/bash` (empty password field in passwd)  
  - Typical system/service accounts and `Debian-exim`.
- **Dependencies:** UID/GID values should map to `group`; password state should correspond to `shadow` for shadow-enabled accounts.
- **Integration role:** Primary identity source (`name, uid, gid, home, shell`) that `usermod` mutates under `--root`.
- **Risks:** `testsuite` exists in `passwd` but is absent from shown `shadow`/`group`/`gshadow`, which may be intentional edge coverage but can also create ambiguous behavior depending on NSS/shadow expectations.
- **Study notes:** High UIDs (424242/424243) are useful to avoid clashes with normal allocation ranges and to test explicit-ID handling.

### `sources/base-system/shadow/tests/chroot/usermod/01_usermod--root/config_chroot/etc/shadow`
- **Purpose:** Secure password/aging database fixture corresponding to `passwd`.
- **Important symbols/config:**  
  - `root` and `myuser` use `$1$...` (MD5-crypt style hashes).  
  - Most system accounts are locked with `*`; `Debian-exim` is `!`.  
  - Aging fields mostly `:12977/12991:0:99999:7:::`.
- **Dependencies:** Must stay aligned with `passwd` usernames for shadow-enabled auth/account tooling.
- **Integration role:** Enables `usermod` and related shadow utilities to exercise password/aging-aware update paths in chroot.
- **Risks:** MD5 hash format is legacy/weak (fine for tests but not production semantics); missing entry for `testsuite` (present in `passwd`) is a deliberate/accidental inconsistency that can affect tool behavior.
- **Study notes:** Locked service accounts plus one modifiable regular user is a classic fixture pattern for account-management tests.

