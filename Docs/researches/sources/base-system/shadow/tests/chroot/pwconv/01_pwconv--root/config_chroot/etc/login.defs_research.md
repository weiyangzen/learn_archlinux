# Research: sources/base-system/shadow/tests/chroot/pwconv/01_pwconv--root/config_chroot/etc/login.defs

Source group: `group-004737-d2d4b2e2a0de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chroot/pwconv/01_pwconv--root/config_chroot/etc/group`
- Purpose: Baseline group database for the chrooted `pwconv` root-case test.
- Important symbols/configuration: Standard system groups (`root`, `daemon`, `tty`, `sudo`, etc.), service groups (`www-data`, `Debian-exim`), and a high UID/GID custom account group `myuser:x:424242:`.
- Dependencies: Must stay consistent with `/etc/passwd` GIDs and `/etc/gshadow` group names.
- Integration role: Provides the non-shadow group source that `pwconv`-adjacent tooling expects to exist and be internally consistent during test execution.
- Risks: Mismatch between group names/GIDs here vs `passwd`/`gshadow` can cause test failures that look like auth logic bugs but are just fixture drift.
- Study notes: Presence of both distro-default and synthetic high-ID entries indicates this fixture tests realistic plus edge-ish identity ranges.

### `sources/base-system/shadow/tests/chroot/pwconv/01_pwconv--root/config_chroot/etc/gshadow`
- Purpose: Shadow group companion file for the same chroot fixture.
- Important symbols/configuration: Most groups locked with `*`; selected groups (`crontab`, `Debian-exim`, `myuser`) use `x`, signaling `/etc/gshadow`-backed group password field behavior.
- Dependencies: One-to-one name alignment with `/etc/group` is required.
- Integration role: Ensures shadow-group state exists before running conversion/validation logic, so tests can verify behavior with preexisting `gshadow`.
- Risks: Any missing or extra group relative to `/etc/group` can trigger synchronization errors and obscure the specific behavior under test.
- Study notes: Mixed `*` and `x` entries seem intentional to exercise handling of different group password markers.

### `sources/base-system/shadow/tests/chroot/pwconv/01_pwconv--root/config_chroot/etc/login.defs`
- Purpose: Login/shadow policy config used inside the chrooted test environment.
- Important symbols/configuration:  
  - Paths/environment: `MAIL_DIR`, `ENV_SUPATH`, `ENV_PATH`  
  - Security/logging: `FAILLOG_ENAB yes`, `SYSLOG_SU_ENAB yes`, `SYSLOG_SG_ENAB yes`, `LOG_UNKFAIL_ENAB no`  
  - Account defaults: `UMASK 022`, `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`  
  - ID ranges: `UID_MIN/GID_MIN 1000`, `UID_MAX/GID_MAX 60000`  
  - Session/login behavior: `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60`, `DEFAULT_HOME yes`, `USERGROUPS_ENAB yes`.
- Dependencies: Consumed by shadow/login utilities; interacts with PAM-managed behavior (many options marked obsolete-by-PAM).
- Integration role: Stabilizes policy-dependent behavior so test results focus on `pwconv` fixture semantics rather than host defaults.
- Risks: Some settings may be ignored or overridden by PAM; assuming full effect in tests can lead to false expectations.
- Study notes: File is Debian-style and heavily commented, useful as a compatibility fixture rather than minimal config.

### `sources/base-system/shadow/tests/chroot/pwconv/01_pwconv--root/config_chroot/etc/passwd`
- Purpose: Primary passwd database fixture that `pwconv` operates on.
- Important symbols/configuration:  
  - `root` has an inline MD5-style hash in passwd (`$1$...`) rather than `x`, relevant for conversion scenarios.  
  - System/service users largely use locked markers (`*` or `!`).  
  - Custom users: `myuser` (`uid/gid 424242`) and `testsuite` (`uid/gid 424243`) with `testsuite` password field empty.
- Dependencies: UID/GID consistency with `/etc/group`; expected interplay with shadow conversion outputs (`/etc/shadow`, not shown here).
- Integration role: Core input state for validating how `pwconv` transforms passwd password fields and account records under root in chroot.
- Risks: Empty password field (`testsuite::...`) and mixed lock/hash markers can produce security-significant behavior differences; tests must assert exact expected conversion outcomes.
- Study notes: Fixture intentionally mixes legacy hash-in-passwd, locked accounts, and empty password entries to cover multiple conversion branches.

