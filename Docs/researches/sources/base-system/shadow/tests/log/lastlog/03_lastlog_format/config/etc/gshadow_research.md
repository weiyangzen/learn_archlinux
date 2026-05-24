# Research: sources/base-system/shadow/tests/log/lastlog/03_lastlog_format/config/etc/gshadow

Source group: `group-006527-ee968535f058`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/log/lastlog/03_lastlog_format/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for a shadow test scenario (`lastlog/03_lastlog_format`), providing group-name/GID/member mappings.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `mail`, etc.) plus test user group `foo:x:1000:`.
  - Supplemental memberships for `foo` appear in multiple groups (`adm`, `lp`, `fax`, `floppy`, `users`).
  - Includes high GID `65534` (`nogroup`) and mixed low/system GIDs.
- **Dependencies**:
  - Must align with `passwd` primary GIDs and with `gshadow` group names.
  - Consumer is likely NSS/shadow parsing in test binaries.
- **Integration role**:
  - Defines group context for accounts used in the test (especially `foo`, `root`, service users).
- **Risks/edge cases**:
  - Potentially intentional mismatch with `gshadow` membership entries can expose parser/consistency handling.
  - Duplicate or unusual memberships may affect expected output ordering in tests.
- **Study notes**:
  - Verify how test framework handles `group` vs `gshadow` disagreements and whether it validates both or treats one as authoritative.

### FILE: `sources/base-system/shadow/tests/log/lastlog/03_lastlog_format/config/etc/gshadow`
- **Purpose**: Secure group metadata fixture (`/etc/gshadow`) paired with `group`.
- **Important symbols/config**:
  - Password fields mostly `*` (disabled), with `x` for `crontab` and `Debian-exim`.
  - Admin/member columns vary; examples: `sys:*::root`, `fax:*:foo:foo`, `cdrom:*:foo:foo`.
  - `foo:*::` exists as a private group entry.
- **Dependencies**:
  - Group names should map to `/etc/group`; membership/admin fields interact with group-management utilities.
- **Integration role**:
  - Enables tests to exercise secure-group parsing and behavior under mixed admin/member states.
- **Risks/edge cases**:
  - Noticeable membership differences from `group` (e.g., `tty`, `users`) may trigger inconsistency paths.
  - Mixed password markers (`*` vs `x`) can expose handling differences in tools.
- **Study notes**:
  - Check whether `03_lastlog_format` directly reads `gshadow` or only requires it to keep account DB realistic.

### FILE: `sources/base-system/shadow/tests/log/lastlog/03_lastlog_format/config/etc/passwd`
- **Purpose**: `/etc/passwd` fixture defining users, UIDs/GIDs, homes, and shells.
- **Important symbols/config**:
  - `root` UID 0 with `/bin/bash`.
  - System/service users (`daemon`, `www-data`, `Debian-exim`, etc.) with mostly non-login shells.
  - Test account `foo:x:1000:1000::/home/foo:/bin/sh`.
  - `nobody` uses UID/GID `65534`.
- **Dependencies**:
  - Usernames must align with `shadow`; primary GIDs should exist in `group`.
- **Integration role**:
  - Provides identity records likely used when generating/parsing `lastlog` output formatting for users.
- **Risks/edge cases**:
  - Empty GECOS fields and varied shells/home paths can affect formatting expectations.
  - Presence of many non-login service accounts can test filtering/selection logic.
- **Study notes**:
  - Confirm whether test target iterates all passwd entries or a subset (`foo`, `root`, etc.).

### FILE: `sources/base-system/shadow/tests/log/lastlog/03_lastlog_format/config/etc/shadow`
- **Purpose**: `/etc/shadow` fixture with password states and aging metadata for passwd users.
- **Important symbols/config**:
  - `root` has an actual hash (`$1$...`), others mostly `*` or `!` (locked/disabled).
  - Aging fields largely uniform: `12977:0:99999:7`.
  - `Debian-exim` and `foo` use `!` (locked).
- **Dependencies**:
  - Username list should match `passwd`.
  - Password state semantics depend on shadow-utils behavior in tests.
- **Integration role**:
  - Supplies authentication/aging context so account records are complete for tooling under test.
- **Risks/edge cases**:
  - MD5-style hash for `root` is legacy format; behavior may differ if code assumes modern hashes only.
  - Locked/disabled markers (`*`, `!`) may be treated differently across utilities.
- **Study notes**:
  - If `lastlog` formatting includes account status filters, these markers are likely intentional coverage points.

