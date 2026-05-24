# Research: sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/config_chroot/etc/login.defs

Source group: `group-004707-6faade4a47b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/config_chroot/etc/group`
- **Purpose:** Primary group database fixture for a `grpck --root` chroot test; supplies system + custom groups with numeric GIDs.
- **Important symbols/config:** Standard `name:passwd:GID:members` format; includes many low-ID system groups, `nogroup` (`65534`), service groups (`crontab`, `Debian-exim`), and custom `myuser:x:424242:`.
- **Dependencies:** Must be consistent with [`etc/gshadow`](sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/config_chroot/etc/gshadow) for group name parity; GIDs should align with primary GIDs in [`etc/passwd`](sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/config_chroot/etc/passwd).
- **Integration role:** Core input for `grpck`; likely used to validate syntax, duplicate IDs/names, and cross-file group consistency under alternate root.
- **Risks/study notes:** `testsuite` user in `passwd` has GID `424243` with no matching group here (possible intentional inconsistency). Member lists are empty, so this fixture focuses more on structural/cross-db checks than membership validation.

### FILE: `sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/config_chroot/etc/gshadow`
- **Purpose:** Shadow-group counterpart fixture for `grpck` validation.
- **Important symbols/config:** `name:passwd:admins:members`; most entries use `*` (locked/no group password), while `crontab`, `Debian-exim`, `myuser` use `x`.
- **Dependencies:** Should map 1:1 by group name with [`etc/group`](sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/config_chroot/etc/group); parsed together by group-check tooling.
- **Integration role:** Enables checks for missing/extra gshadow entries and field-format correctness.
- **Risks/study notes:** Password marker differences (`*` vs `x`) may be deliberate coverage for acceptable variants. Ordering differs from `group`; tools should match by name, not line position.

### FILE: `sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/config_chroot/etc/login.defs`
- **Purpose:** Baseline shadow-suite configuration present inside chroot test root.
- **Important symbols/config:** Includes account-policy defaults (`PASS_*`, `UID_MIN/MAX`, `GID_MIN/MAX`, `UMASK`, `USERGROUPS_ENAB`, logging toggles, PATHs).
- **Dependencies:** Read by multiple shadow utilities; not group DB itself, but part of expected runtime environment for tool behavior.
- **Integration role:** Stabilizes test environment so utilities run with predictable defaults when invoked with `--root`.
- **Risks/study notes:** Large legacy/debian-style config with many PAM-obsoleted options commented. For `grpck` specifically, most keys are likely non-critical, but presence avoids config-missing side effects in shared test harnesses.

### FILE: `sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/config_chroot/etc/passwd`
- **Purpose:** User-account fixture to pair with group/shadow data in chroot.
- **Important symbols/config:** Standard `name:passwd:UID:GID:gecos:home:shell`; includes system users, `Debian-exim`, custom `myuser`, plus `testsuite::424243:424243`.
- **Dependencies:** Primary GIDs should resolve in [`etc/group`](sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/config_chroot/etc/group); password placeholders relate to [`etc/shadow`](sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/config_chroot/etc/shadow).
- **Integration role:** Secondary consistency input; group checks can rely on user/group linkage in some validations.
- **Risks/study notes:** `testsuite` has empty passwd field and no corresponding shadow entry in provided `shadow` file; GID `424243` also lacks matching group. These look like intentional edge conditions for robustness/negative-path behavior.

### FILE: `sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/config_chroot/etc/shadow`
- **Purpose:** Secure password-aging fixture for passwd users.
- **Important symbols/config:** `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; `root`/`myuser` have MD5-style hashes (`$1$...`), service users mostly `*`, `Debian-exim` uses `!` (locked).
- **Dependencies:** Should correspond to account names in [`etc/passwd`](sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/config_chroot/etc/passwd).
- **Integration role:** Completes account database set for chrooted shadow-tool execution.
- **Risks/study notes:** `testsuite` exists in `passwd` but not here, indicating deliberate inconsistency. Hash algorithm is old MD5 format, useful for legacy parsing coverage rather than modern password policy realism.

