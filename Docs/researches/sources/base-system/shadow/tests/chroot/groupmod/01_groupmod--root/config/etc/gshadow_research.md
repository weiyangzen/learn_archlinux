# Research: sources/base-system/shadow/tests/chroot/groupmod/01_groupmod--root/config/etc/gshadow

Source group: `group-004700-50cf8c9e755d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chroot/groupmod/01_groupmod--root/config/etc/group`
- **Purpose:** Baseline group database for a `groupmod --root` chroot test fixture.
- **Important symbols/config:**
  - Standard system groups with fixed low GIDs (`root:0`, `daemon:1`, …).
  - Administrative/service groups (`sudo:27`, `audio:29`, `www-data:33`, `shadow:42`).
  - High/system-reserved mapping (`nogroup:65534`).
  - Test-relevant service groups at the end (`crontab:101`, `Debian-exim:102`).
- **Dependencies:** Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
- **Integration role:** Input state that `groupmod` mutates/validates during chrooted tests.
- **Risks:** Duplicate/misaligned GIDs or missing peer entries in `gshadow` can break expected behavior and produce false negatives in tests.
- **Study notes:** This file has no member lists (4th field empty), so tests here likely focus on group identity/metadata changes, not membership edits.

## `sources/base-system/shadow/tests/chroot/groupmod/01_groupmod--root/config/etc/gshadow`
- **Purpose:** Secure group metadata companion to `etc/group` in the same fixture.
- **Important symbols/config:**
  - Format `group:password:admins:members`.
  - Most groups use `*` (locked/unset group password).
  - `crontab` and `Debian-exim` use `x` as password field placeholder.
  - Admin/member fields are empty across entries.
- **Dependencies:** Name-level one-to-one alignment with `etc/group` is required.
- **Integration role:** Lets `groupmod` test code verify synchronized updates across `group`/`gshadow`.
- **Risks:** Divergence from `group` (missing/extra group names) can cause tool errors or inconsistent updates.
- **Study notes:** Mixed `*` vs `x` values can be intentional fixture coverage for differing legacy states.

## `sources/base-system/shadow/tests/chroot/groupmod/01_groupmod--root/config/etc/passwd`
- **Purpose:** Baseline user database for chroot test environment.
- **Important symbols/config:**
  - Canonical account fields: `name:passwd:uid:gid:gecos:home:shell`.
  - Root account present with `/bin/bash`; many system accounts use `/bin/sh`; `Debian-exim` uses `/bin/false`.
  - Primary GIDs correspond to groups in `etc/group` (for listed accounts).
  - Includes `nobody` (`uid/gid 65534`) but not users for every group.
- **Dependencies:** Primary GID references depend on `etc/group`; password placeholders depend on `etc/shadow`.
- **Integration role:** Supports cross-file consistency checks when group IDs/names are changed by `groupmod`.
- **Risks:** If a group GID is changed without proper propagation/validation, user primary-group mapping can become invalid.
- **Study notes:** Sparse account set indicates minimal fixture design: just enough principals to exercise group metadata behavior.

## `sources/base-system/shadow/tests/chroot/groupmod/01_groupmod--root/config/etc/shadow`
- **Purpose:** Secure password-aging data paired with `passwd` entries in the fixture.
- **Important symbols/config:**
  - Root has an actual hash; many system users are locked with `*`; `Debian-exim` locked with `!`.
  - Aging fields are populated (`lastchg`, `min`, `max`, `warn`) with common defaults.
- **Dependencies:** Must contain same usernames as `passwd` for valid account database state.
- **Integration role:** Primarily environmental completeness; not directly group-focused, but required for realistic chroot identity files.
- **Risks:** Username mismatch with `passwd` can invalidate account operations in tests even if `groupmod` logic is correct.
- **Study notes:** Presence of realistic aging values suggests fixture aims to mimic a Debian-like system baseline, reducing incidental tool behavior differences.

