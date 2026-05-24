# Research: sources/base-system/shadow/tests/usertools/29_usermod-c_locked_gshadow/config/etc/gshadow

Source group: `group-007423-f1d0b87893b7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/29_usermod-c_locked_gshadow/config/etc/group`
- Purpose: Base `/etc/group` fixture for a `shadow` usertools test case; provides canonical group names, GIDs, and member lists used by the test harness.
- Important symbols/configuration: Standard system groups (`root`, `daemon`, `adm`, etc.), service groups (`www-data`, `Debian-exim`), and user-private group `foo:x:1000:`. Membership highlights include `adm` and `lp` containing `foo`, plus `users:x:100:foo`.
- Dependencies: Must align with `/etc/passwd` primary GIDs and with `/etc/gshadow` group names; group membership semantics are shared with `gshadow`.
- Integration role: Acts as the non-shadow group database that `usermod`/group APIs read and may update depending on flags and locking behavior.
- Risks: Several entries differ from `gshadow` membership/admin fields (for example `users`, `tty`, `disk`, `cdrom`), which can expose sync/merge edge cases and tool behavior differences.
- Study notes: Verify which operations in this specific test are expected to consult `group` only vs both `group` and `gshadow`, and whether divergence is intentional test stimulus.

### FILE: `sources/base-system/shadow/tests/usertools/29_usermod-c_locked_gshadow/config/etc/gshadow`
- Purpose: Shadow-group fixture paired with `/etc/group`, modeling protected group metadata (password/admin/member fields).
- Important symbols/configuration: Format `group:passwd:admins:members`; most groups use `*` (non-usable group password), while `crontab` and `Debian-exim` use `x`. Admin/member examples: `fax:*:foo:foo`, `disk:*:foo:`, `cdrom:*:foo:foo`.
- Dependencies: Name-level parity with `/etc/group` is required; membership/admin interpretation depends on shadow-utils group handling.
- Integration role: Critical for testing behavior when shadow group data exists and may be locked/unavailable; commands that modify supplementary groups may need coherent `group`+`gshadow` updates.
- Risks: Intentional-looking inconsistencies versus `/etc/group` can trigger warnings, no-op updates, or failure paths depending on strictness and lock order.
- Study notes: Track expected lock/open sequence and fallback behavior when `gshadow` is locked, especially whether the test expects graceful handling for operations not requiring group mutation.

### FILE: `sources/base-system/shadow/tests/usertools/29_usermod-c_locked_gshadow/config/etc/passwd`
- Purpose: User account fixture defining identity records, UID/GID mapping, home directories, and login shells.
- Important symbols/configuration: `foo:x:1000:1000::/home/foo:/bin/false`; service users like `Debian-exim` also non-login. System accounts mostly preserve Debian-like defaults.
- Dependencies: Primary GID references `/etc/group` (`foo` group exists as GID 1000); usernames must map to `/etc/shadow` entries one-to-one.
- Integration role: Source of account attributes that `usermod` updates for non-password fields (for example comment/home/shell depending on flags).
- Risks: Non-login shells and service accounts reduce accidental auth surface, but mismatches with shadow/group files would break account-tool assumptions.
- Study notes: For a `usermod -c`-style scenario, this file is likely the principal target (GECOS/comment field), so baseline values here are key to expected diffs.

### FILE: `sources/base-system/shadow/tests/usertools/29_usermod-c_locked_gshadow/config/etc/shadow`
- Purpose: Password/aging fixture for the same accounts in `/etc/passwd`.
- Important symbols/configuration: Root has a real hash (`$1$...`, MD5-crypt style). Most system accounts use `*` (no password login). `Debian-exim` and `foo` use `!` (locked password). Aging fields are mostly `12977:0:99999:7`.
- Dependencies: Strict username parity with `/etc/passwd`; semantics of `*` vs `!` are interpreted by shadow-utils and PAM/login stack.
- Integration role: Used for auth-state preservation while user attribute operations run; confirms that non-password changes should not unintentionally alter lock/hash state.
- Risks: Mixed lock markers (`*` and `!`) can surface code paths that treat disabled vs locked credentials differently; root MD5 hash indicates legacy fixture assumptions.
- Study notes: In regression checks, confirm shadow entries for untouched users remain byte-stable after the tested `usermod` action, especially under group-shadow lock conditions.

