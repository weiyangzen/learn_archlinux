# Research: sources/base-system/shadow/tests/passwd/13_passwd_--warndays_root/config/etc/gshadow

Source group: `group-006872-ee29bfad3367`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/passwd/13_passwd_--warndays_root/config/etc/group`

- **Purpose:** Fixture group database for a `shadow` test case targeting `passwd --warndays` behavior for `root`.
- **Important symbols/config:** Standard `/etc/group` format `name:x:GID:members`; mostly system groups plus `foo:x:1000:`; includes `root` (GID 0), `users` (100), `nogroup` (65534), and service groups (`crontab`, `Debian-exim`).
- **Dependencies:** Must stay GID-consistent with `/etc/passwd` primary group IDs; paired with `/etc/gshadow` by group name.
- **Integration role:** Supplies deterministic group resolution context for account/password mutation tests.
- **Risks:** Name/GID drift vs `passwd` fixture can cause unrelated test failures; extra/missing groups may change tool output or warnings in ways unrelated to `--warndays`.
- **Study notes:** Verify one-to-one group-name coverage with `gshadow`; confirm key GIDs used by users (`0`, `1000`, `65534`) exist.

### FILE: `sources/base-system/shadow/tests/passwd/13_passwd_--warndays_root/config/etc/gshadow`

- **Purpose:** Secure group metadata companion to `group` fixture.
- **Important symbols/config:** `/etc/gshadow` format `name:passwd:admins:members`; most entries use `*` (no group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Group names should match `/etc/group`; tools that read shadow-group state may require this file even if group passwords are not central to this test.
- **Integration role:** Keeps test environment realistic for shadow utilities that expect both group DB files.
- **Risks:** Group-name mismatch with `/etc/group` can break lookups; unusual password marker differences (`*` vs `x`) can alter edge behavior in some parsers.
- **Study notes:** Confirm complete name parity with `group`; member/admin lists are empty, so this fixture isolates password-aging behavior from group membership complexity.

### FILE: `sources/base-system/shadow/tests/passwd/13_passwd_--warndays_root/config/etc/passwd`

- **Purpose:** User-account fixture for the `passwd` test, including target accounts (`root`, `foo`) and typical system users.
- **Important symbols/config:** `/etc/passwd` format `login:x:UID:GID:GECOS:home:shell`; `x` indicates password in `/etc/shadow`; `root` is UID/GID 0 with `/bin/bash`; `foo` is UID/GID 1000 with `/bin/false`.
- **Dependencies:** Usernames/UIDs/GIDs must align with `/etc/shadow` and `/etc/group`; especially `root`, `foo`, `Debian-exim`, `nobody`.
- **Integration role:** Defines account universe that `passwd` operates on when applying warn-days updates.
- **Risks:** Inconsistent usernames with `/etc/shadow` can cause “user unknown”/lookup errors; shell/home choices may accidentally affect test harness behavior if login-like commands are invoked.
- **Study notes:** `root` and `foo` are the likely mutable test subjects; primary group mapping includes shared `nogroup` usage (`sync`/`nobody`).

### FILE: `sources/base-system/shadow/tests/passwd/13_passwd_--warndays_root/config/etc/shadow`

- **Purpose:** Password and aging-policy fixture; central file for validating `--warndays` effects.
- **Important symbols/config:** `/etc/shadow` format `login:hash:lastchg:min:max:warn:inactive:expire:reserved`; current `warn` is `7` for all listed users; `root` has an MD5-style hash (`$1$...`), `foo` also hashed, many system users `*`, `Debian-exim` is locked (`!`).
- **Dependencies:** Must be username-consistent with `/etc/passwd`; `passwd` updates for `root` should modify this file’s aging fields.
- **Integration role:** Source of truth for pre/post assertions in the `13_passwd_--warndays_root` test.
- **Risks:** Day-count fields (`12977`, `12991`) are static fixture values; parser assumptions about lock markers (`*`, `!`) or hash type could cause portability issues; weak legacy hash format is test-only but security-sensitive if reused.
- **Study notes:** Track only expected field deltas (likely `warn` for `root`) during assertions; avoid coupling tests to unrelated accounts’ unchanged aging values.

