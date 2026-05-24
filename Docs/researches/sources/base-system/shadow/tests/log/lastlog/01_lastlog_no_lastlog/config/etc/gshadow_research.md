# Research: sources/base-system/shadow/tests/log/lastlog/01_lastlog_no_lastlog/config/etc/gshadow

Source group: `group-006521-4fd1d5f3638c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/01_lastlog_no_lastlog/config/etc/group)
- **Purpose:** Baseline UNIX group database for a test fixture where account/group resolution is needed without relying on host `/etc/group`.
- **Important symbols/config:**
  - Standard system groups (`root`, `daemon`, `adm`, `sudo`, `users`, `nogroup`) plus test user group `foo:x:1000:`.
  - Supplemental memberships for `foo` and `root` (for example `adm`, `lp`, `fax`, `floppy`) create non-trivial group topology.
- **Dependencies:** Must stay consistent with [passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/01_lastlog_no_lastlog/config/etc/passwd) (GIDs) and [gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/01_lastlog_no_lastlog/config/etc/gshadow) (admin/member lists).
- **Integration role:** Supplies deterministic NSS-style group data during `shadow` lastlog test execution.
- **Risks:** Divergence from `gshadow` membership/admin fields can cause behavior differences in tools that cross-check both files.
- **Study notes:** Presence of Debian-like defaults suggests fixture realism rather than minimal synthetic data.

### [etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/01_lastlog_no_lastlog/config/etc/gshadow)
- **Purpose:** Shadowed group security metadata (password/admin/member fields) paired with `group`.
- **Important symbols/config:**
  - Most entries use `*` (locked/no valid group password).
  - `crontab` and `Debian-exim` use `x`, indicating lookup in separate auth context.
  - Explicit admin/member assignments for a few groups (for example `fax:*:foo:foo`).
- **Dependencies:** Schema mirrors [group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/01_lastlog_no_lastlog/config/etc/group) one-to-one by group name.
- **Integration role:** Enables tests to exercise group security parsing paths, not just plain membership parsing.
- **Risks:** Visible inconsistencies vs `group` (for example `tty` has `foo` here but empty in `group`; `users` has members in `group` but none here) may be intentional edge cases, but can be mistaken for fixture corruption.
- **Study notes:** Good candidate to verify whether tested code trusts `group` only, `gshadow` only, or merge semantics.

### [etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/01_lastlog_no_lastlog/config/etc/passwd)
- **Purpose:** User account identity fixture for UID/GID/home/shell resolution.
- **Important symbols/config:**
  - System/service users with classic low UIDs; `nobody` at `65534`.
  - Test account `foo:x:1000:1000::/home/foo:/bin/false`.
  - Login shells mostly `/bin/sh`; disabled/service shells include `/bin/false`.
- **Dependencies:** Primary GIDs should map to [group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/01_lastlog_no_lastlog/config/etc/group); password fields are placeholders resolved via [shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/01_lastlog_no_lastlog/config/etc/shadow).
- **Integration role:** Core identity source used by account-management and lastlog-related code paths to resolve account targets.
- **Risks:** Some groups/users (for example `sync`, `nobody`) may not appear symmetrically across all files, which can trigger edge behavior depending on parser strictness.
- **Study notes:** Fixture includes both interactive-style and locked/service accounts, useful for coverage of “should/shouldn’t have login history” logic.

### [etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/01_lastlog_no_lastlog/config/etc/shadow)
- **Purpose:** Secure password-aging/authentication metadata for users in `passwd`.
- **Important symbols/config:**
  - `root` has an MD5-crypt hash (`$1$...`), others mostly `*` (no password login) or `!` (locked).
  - Aging fields are populated (`lastchg:min:max:warn` pattern like `12977:0:99999:7`).
- **Dependencies:** Must align by username with [passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/01_lastlog_no_lastlog/config/etc/passwd).
- **Integration role:** Lets tests differentiate enabled root auth vs locked/service accounts while still having valid shadow structure.
- **Risks:** Real-looking hash material, even in test data, can raise policy concerns if copied into broader fixtures; parser behavior may vary between `*` and `!`.
- **Study notes:** Mixed lock states are useful for validating that lastlog/no-lastlog logic is independent from password validity.

