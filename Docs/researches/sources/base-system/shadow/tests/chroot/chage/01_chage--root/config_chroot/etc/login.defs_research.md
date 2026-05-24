# Research: sources/base-system/shadow/tests/chroot/chage/01_chage--root/config_chroot/etc/login.defs

Source group: `group-004660-71e71dd98162`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chroot/chage/01_chage--root/config_chroot/etc/group`
- **Purpose:** Static group database for the chroot fixture used by `shadow` `chage --root` tests.
- **Important symbols/config:** Standard system GIDs plus test identity `myuser:x:424242:`; includes `nogroup` (`65534`) and Debian-style service groups.
- **Dependencies:** Parsed with `/etc/passwd` for primary/supplementary group resolution by libc/NSS file backend and shadow tools.
- **Integration role:** Provides deterministic group namespace inside test chroot so account-aging operations can run without host contamination.
- **Risks/study notes:** `myuser` exists here, but `testsuite` user (present in `passwd`) has no matching group entry (`424243`), which may be intentional edge coverage for lookup behavior.

### `sources/base-system/shadow/tests/chroot/chage/01_chage--root/config_chroot/etc/gshadow`
- **Purpose:** Secure group metadata companion to `group` in the same chroot fixture.
- **Important symbols/config:** Most entries are locked (`*`), while `crontab`, `Debian-exim`, `myuser` use `x` placeholder in password field.
- **Dependencies:** Consumed with `/etc/group` by tools that manage/inspect group passwords/admin/member lists.
- **Integration role:** Ensures group-shadow file presence/format is realistic for tests touching rooted account databases.
- **Risks/study notes:** Password field style is mixed (`*` vs `x`), useful for compatibility testing but can hide assumptions in parsers expecting one convention.

### `sources/base-system/shadow/tests/chroot/chage/01_chage--root/config_chroot/etc/login.defs`
- **Purpose:** Policy defaults for shadow/login utilities inside the chroot test environment.
- **Important symbols/config:** `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`; `UID_MIN/GID_MIN 1000`; `UMASK 022`; `ENV_PATH`/`ENV_SUPATH`; `DEFAULT_HOME yes`; Debian-oriented comments and PAM-obsoleted flags.
- **Dependencies:** Read by shadow suite utilities (including account-management commands) and interacts with PAM expectations.
- **Integration role:** Supplies deterministic aging and account policy defaults that influence how `chage`/related tools compute and display values.
- **Risks/study notes:** Many options are marked PAM-obsoleted, so behavior can differ from modern host systems; this is good for fixture stability but can diverge from real deployments.

### `sources/base-system/shadow/tests/chroot/chage/01_chage--root/config_chroot/etc/passwd`
- **Purpose:** User account map for the chroot fixture.
- **Important symbols/config:** `root` shell `/bin/bash`; target-like test users `myuser:x:424242:424242:/home/:/bin/sh` and `testsuite::424243:424243:/home:/bin/bash` (empty password field in `passwd`).
- **Dependencies:** Cross-referenced with `shadow` for password/aging data and `group` for GID mapping.
- **Integration role:** Provides subjects for `chage --root` operations and edge cases (service users, locked shells, high UID test users).
- **Risks/study notes:** `testsuite` is present in `passwd` but absent in `shadow`, a deliberate-looking partial-account condition that may exercise error paths.

### `sources/base-system/shadow/tests/chroot/chage/01_chage--root/config_chroot/etc/shadow`
- **Purpose:** Password hashes and aging fields used by the chrooted account-aging tests.
- **Important symbols/config:** `root` and `myuser` have MD5-crypt hashes (`$1$...`); many service users locked with `*`; `Debian-exim` locked with `!`; aging tuples mostly `:12977/12991:0:99999:7:::`.
- **Dependencies:** Must align with `passwd` usernames; parsed by shadow utilities (`chage`, `passwd`, login stack components).
- **Integration role:** Core data file for validating `chage --root` reads/writes of aging metadata.
- **Risks/study notes:** MD5 hashes are weak by modern standards but acceptable in fixtures; absence of `testsuite` entry is a notable negative-case condition for account-aging logic.

