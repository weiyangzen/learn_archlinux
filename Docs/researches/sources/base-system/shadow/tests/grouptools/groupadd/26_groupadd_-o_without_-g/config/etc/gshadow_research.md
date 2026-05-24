# Research: sources/base-system/shadow/tests/grouptools/groupadd/26_groupadd_-o_without_-g/config/etc/gshadow

Source group: `group-006111-82dc426b92da`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/groupadd/26_groupadd_-o_without_-g/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for test case `groupadd -o without -g`.
- **Important symbols/configuration:** Standard system groups with fixed GIDs (`root:0`, `users:100`, `nogroup:65534`, `crontab:101`, `Debian-exim:102`). Format is canonical `name:x:gid:members`.
- **Dependencies:** Must stay name/GID-aligned with `gshadow`; referenced indirectly by `passwd` primary GIDs.
- **Integration role:** Primary file `groupadd` would edit. For this negative-option test, this file is likely expected to remain unchanged.
- **Risks:** Fixture is distro-specific (Debian-like group set/order), so portability assumptions can break if tests expect exact ordering/content.
- **Study notes:** Focus on whether test asserts “no write” or “error path”; this file is the key diff target.

### `sources/base-system/shadow/tests/grouptools/groupadd/26_groupadd_-o_without_-g/config/etc/gshadow`
- **Purpose:** Baseline `/etc/gshadow` companion fixture for the same test.
- **Important symbols/configuration:** One entry per group; mostly `*` (locked/no usable group password), with `x` for `crontab` and `Debian-exim`; empty admin/member lists.
- **Dependencies:** Must mirror group names from `/etc/group` exactly for consistency checks.
- **Integration role:** `groupadd` normally updates both `group` and `gshadow`; this file helps verify synchronized behavior even on failures.
- **Risks:** Any name mismatch vs `/etc/group` can cause false failures unrelated to `-o/-g` logic.
- **Study notes:** Check whether harness validates both files together after command failure.

### `sources/base-system/shadow/tests/grouptools/groupadd/26_groupadd_-o_without_-g/config/etc/passwd`
- **Purpose:** Minimal system-user fixture providing realistic account context.
- **Important symbols/configuration:** Users map to group GIDs in `/etc/group` (`root:0:0`, `sync:4:65534`, `Debian-exim:102:102`); mostly non-login shells.
- **Dependencies:** GID references depend on `/etc/group`; paired with `/etc/shadow` for account completeness.
- **Integration role:** Not the direct write target for `groupadd`, but supports consistent NSS/account database state in test environment.
- **Risks:** If GID mappings drift from `/etc/group`, unrelated account-resolution errors may mask groupadd behavior.
- **Study notes:** Treat as supporting fixture; verify consistency rather than command-side mutations.

### `sources/base-system/shadow/tests/grouptools/groupadd/26_groupadd_-o_without_-g/config/etc/shadow`
- **Purpose:** Password-aging/auth fixture paired with `/etc/passwd`.
- **Important symbols/configuration:** `root` has a hashed password; most system accounts are locked with `*`; `Debian-exim` locked with `!`; aging fields (`lastchg`, `min`, `max`, `warn`) are populated.
- **Dependencies:** Username set must match `/etc/passwd`.
- **Integration role:** Provides a complete `/etc` identity dataset so tests run in a realistic isolated root without auth-file parse issues.
- **Risks:** Contains an actual hash string (fixture-only, but still sensitive style); stale aging values could affect tests that unexpectedly read policy.
- **Study notes:** For this specific groupadd option test, expect no functional interaction beyond environment validity.

