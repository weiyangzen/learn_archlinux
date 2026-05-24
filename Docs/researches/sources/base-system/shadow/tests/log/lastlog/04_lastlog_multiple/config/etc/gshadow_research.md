# Research: sources/base-system/shadow/tests/log/lastlog/04_lastlog_multiple/config/etc/gshadow

Source group: `group-006530-2fbd38607db8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/lastlog/04_lastlog_multiple/config/etc/group`
- **Purpose**: Test fixture for `/etc/group` in a `shadow` lastlog test scenario (multiple users/groups).
- **Important symbols/config**:
  - System groups (`root`, `daemon`, `adm`, `tty`, etc.) plus custom `foo:x:1000:`.
  - Supplemental memberships for `foo` and `root` across groups (`adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies**:
  - Must align with [`passwd`](#sourcesbase-systemshadowtestsloglastlog04_lastlog_multipleconfigetcpasswd) user names and GIDs.
  - Should be compared with [`gshadow`](#sourcesbase-systemshadowtestsloglastlog04_lastlog_multipleconfigetcgshadow) for membership/admin consistency.
- **Integration role**: Supplies group lookup context for account/session-related test behavior.
- **Risks**:
  - `bar` (GID 1001) and `baz` (GID 1002) primary groups are missing here.
  - Potential intentional divergence from `gshadow` membership/admin fields.
- **Study notes**: This fixture mixes realistic distro-like groups with crafted inconsistencies, useful for parser/edge-case coverage.

### `sources/base-system/shadow/tests/log/lastlog/04_lastlog_multiple/config/etc/gshadow`
- **Purpose**: Secure group metadata fixture (`/etc/gshadow`) paired with the same test case.
- **Important symbols/config**:
  - Mostly locked group passwords (`*`), with `crontab` and `Debian-exim` using `x`.
  - Admin/member fields include targeted entries for `foo` (e.g., `disk`, `fax`, `cdrom`, `tty`).
- **Dependencies**:
  - Mirrors group names from `/etc/group`.
  - Cross-file consistency matters for tools reading both databases.
- **Integration role**: Exercises how test code handles shadow-group admin/member semantics.
- **Risks**:
  - Membership/admin differences vs `/etc/group` can trigger divergent behavior depending on parser precedence.
- **Study notes**: Presence of non-empty admin/member fields in selected groups suggests intentional permission/membership edge testing.

### `sources/base-system/shadow/tests/log/lastlog/04_lastlog_multiple/config/etc/passwd`
- **Purpose**: `/etc/passwd` account fixture defining users for the test.
- **Important symbols/config**:
  - Standard system accounts plus custom users: `foo` (1000), `bar` (1001), `baz` (1002).
  - Shell diversity includes `/bin/bash`, `/bin/sh`, `/bin/false`, `/bin/sync`.
- **Dependencies**:
  - UIDs/usernames must match `/etc/shadow`.
  - Primary GIDs should exist in `/etc/group` for full consistency.
- **Integration role**: Primary identity source for user enumeration likely used by lastlog-related tests.
- **Risks**:
  - `bar` and `baz` reference primary GIDs not present in `/etc/group`, a likely negative/edge condition.
- **Study notes**: Account mix appears designed to include enabled service users, locked human users, and missing-group cases.

### `sources/base-system/shadow/tests/log/lastlog/04_lastlog_multiple/config/etc/shadow`
- **Purpose**: `/etc/shadow` credential/aging fixture for the same user set.
- **Important symbols/config**:
  - `root` has a real hash; many system users use `*`; `bar`, `Debian-exim`, `foo`, `baz` are locked with `!`.
  - Uniform aging defaults (`0:99999:7`) across entries.
- **Dependencies**:
  - Username parity with `/etc/passwd` is required (present here).
- **Integration role**: Provides authentication state and aging metadata that can affect login/account activity paths.
- **Risks**:
  - Locked accounts plus mixed password markers (`*`, `!`, hash) may yield different handling across utilities if parsing assumptions are weak.
- **Study notes**: This file intentionally spans active, system-disabled, and explicitly locked account states, useful for robustness testing.

