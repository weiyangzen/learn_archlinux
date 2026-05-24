# Research: sources/base-system/shadow/tests/cktools/pwck/26_pwck_usage-s-r/config/etc/gshadow

Source group: `group-005008-d971e18df57d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/26_pwck_usage-s-r/config/etc/group`
- **Purpose:** Test fixture for group database state in a `pwck` usage scenario (`-s -r` per directory name), likely as part of a full `/etc` snapshot.
- **Important symbols/config:**
  - Standard `name:passwd:GID:members` format.
  - Mix of system groups (`0-102`), special `nogroup` (`65534`), and local user group `foo` (`1000`).
  - Supplemental memberships for `foo` appear in several groups (`adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies:** Must stay consistent with `gshadow` for member/admin lists and with `passwd` for primary GID mappings.
- **Integration role:** Provides group-side truth for account consistency checks in the test harness.
- **Risks/edge cases in fixture:**
  - Possible intentional mismatches vs `gshadow` (for example `tty`, `cdrom`, `users`) can trigger checker diagnostics.
  - Legacy distro-flavored group set may make assumptions Debian-specific.
- **Study notes:** Compare this file line-by-line with `gshadow` to identify exactly which inconsistencies the test expects tools to report or ignore.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/26_pwck_usage-s-r/config/etc/gshadow`
- **Purpose:** Shadowed group metadata fixture paired with `group`.
- **Important symbols/config:**
  - `name:passwd:admins:members` format.
  - Mostly locked group passwords (`*`), with `x` for `crontab` and `Debian-exim` (not typical in hardened modern setups, likely intentional test data).
  - Contains admin/member data not always mirrored in `group` (for example `tty`, `disk`, `cdrom`, `users`).
- **Dependencies:** Coupled to `group`; semantic consistency is expected by group-check tooling.
- **Integration role:** Enables testing of group shadow consistency handling, including member/admin divergence.
- **Risks/edge cases in fixture:**
  - Divergent membership/admin fields can produce warnings/errors depending on checker strictness and flags.
  - Mixed password markers (`*`, `x`) may be used to exercise parser/validation branches.
- **Study notes:** Track whether the test treats admin-only entries (no members) as acceptable or as reportable anomalies.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/26_pwck_usage-s-r/config/etc/passwd`
- **Purpose:** Primary account database fixture for `pwck`.
- **Important symbols/config:**
  - Standard `name:passwd:UID:GID:GECOS:home:shell`.
  - Includes root + classic system/service users + local `foo` (`UID/GID 1000`).
  - Non-login shells used for service/local test accounts (`/bin/false` for `Debian-exim`, `foo`).
  - `nobody` and `sync` tied to GID `65534` (`nogroup`).
- **Dependencies:** Must align with `shadow` (same usernames/order semantics depending on tool behavior) and reference valid GIDs from `group`.
- **Integration role:** Core input under test for account-field validation and cross-file consistency with `shadow`.
- **Risks/edge cases in fixture:**
  - Debian-style account set may include fields absent on other distros.
  - Empty GECOS for some entries can exercise permissive vs strict validation paths.
- **Study notes:** For `pwck -s`, check whether output expects sorted entries by UID/name and whether this fixture is intentionally unsorted.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/26_pwck_usage-s-r/config/etc/shadow`
- **Purpose:** Password-aging and credential shadow fixture paired with `passwd`.
- **Important symbols/config:**
  - `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - Root has an actual hash (`$1$...`, MD5-crypt style); most system users are locked with `*`.
  - `Debian-exim` and `foo` use `!` (locked).
  - Aging values mostly uniform (`min=0`, `max=99999`, `warn=7`) with old epoch-day stamps (`12977`, `12991`).
- **Dependencies:** Username set should match `passwd` exactly for `pwck` consistency checks.
- **Integration role:** Supplies shadow-side validation targets (missing entries, malformed fields, aging semantics).
- **Risks/edge cases in fixture:**
  - Obsolete hash format for root is insecure in production but valid as test data.
  - Mixed lock markers (`*` vs `!`) may intentionally test parser normalization/diagnostics.
- **Study notes:** Validate whether this case is focused on read-only/report behavior (`-r`) versus auto-fix behavior, especially if mismatches are present but should not be rewritten.

