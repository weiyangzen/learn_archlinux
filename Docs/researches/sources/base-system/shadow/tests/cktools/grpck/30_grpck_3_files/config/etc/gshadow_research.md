# Research: sources/base-system/shadow/tests/cktools/grpck/30_grpck_3_files/config/etc/gshadow

Source group: `group-004922-fc502457625c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/cktools/grpck/30_grpck_3_files/config/etc/group`
- **Purpose:** Group database fixture for `grpck` integrity checks (name/GID/format/cross-file consistency).
- **Important symbols/config:** Classic 4-field lines `name:passwd:GID:members`; all passwd fields are `x` (defer secret to `gshadow`), member lists are empty; includes Debian-style system groups (`crontab:101`, `Debian-exim:102`) and `nogroup:65534`.
- **Dependencies:** Should map 1:1 by group name to `gshadow`; GIDs should satisfy primary group references from `passwd` (e.g., `root:0`, `www-data:33`, `games:60`, `nobody/sync -> 65534`).
- **Integration role:** Baseline “mostly clean” group namespace used to verify parser and cross-file checks without noisy member-list issues.
- **Risks:** Empty member lists reduce coverage of username-member validation paths; accidental GID/name drift versus `gshadow`/`passwd` will cause `grpck` failures.
- **Study notes:** `x` in `/etc/group` is expected when shadow-group storage is enabled.

### `sources/base-system/shadow/tests/cktools/grpck/30_grpck_3_files/config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture for secure group metadata checks.
- **Important symbols/config:** 4-field format `name:passwd:admins:members`; most passwd fields are `*` (locked/no usable group password), admin/member fields empty; `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Must have corresponding entries for each `group` name; admin/member usernames (if present) must exist in `passwd` (none present here).
- **Integration role:** Enables `grpck` bidirectional consistency checks between `/etc/group` and `/etc/gshadow`.
- **Risks:** Nonstandard-looking `x` password tokens may be sensitive to stricter validation logic; any missing or duplicated group name is fatal for check flow.
- **Study notes:** This file intentionally mirrors group names, emphasizing structural consistency over membership semantics.

### `sources/base-system/shadow/tests/cktools/grpck/30_grpck_3_files/config/etc/passwd`
- **Purpose:** Account fixture providing user namespace and primary GID mappings.
- **Important symbols/config:** Standard 7-field passwd entries; mostly system/service accounts, plus `root`, `nobody`, `Debian-exim`; shells include `/bin/sh`, `/bin/bash`, `/bin/false`.
- **Dependencies:** Usernames should align with `shadow`; primary GIDs depend on valid entries in `group`.
- **Integration role:** Supports cross-validation context for tools that check referenced users/groups; for `grpck`, mainly relevant if group member/admin names are populated.
- **Risks:** Minimal interactive-user coverage; if reused outside this harness, legacy-style account settings/shells may not match modern policy.
- **Study notes:** Good fixture for deterministic UID/GID relationships, not for testing complex group membership lists.

### `sources/base-system/shadow/tests/cktools/grpck/30_grpck_3_files/config/etc/shadow`
- **Purpose:** Password-aging/security companion for `passwd` accounts in the test root.
- **Important symbols/config:** 9-field shadow entries; `root` has an actual hash (`$1$...`, MD5-crypt style), most system accounts use `*`, `Debian-exim` uses `!`; aging values are fixed (`12977/12991`, `0:99999:7`).
- **Dependencies:** Requires 1:1 username correspondence with `passwd`.
- **Integration role:** Completes realistic `/etc` account state for cktools test environments; likely indirect for this `grpck` case but important for shared harness consistency.
- **Risks:** Legacy hash format and static aging dates can trigger policy/security warnings if interpreted outside test scope.
- **Study notes:** `*` and `!` are lock/disable markers, useful when comparing account-state semantics across shadow tools.

