# Research: sources/base-system/shadow/tests/log/lastlog/05_lastlog-u_ID/config/etc/gshadow

Source group: `group-006533-1775cd4e3975`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/base-system/shadow/tests/log/lastlog/05_lastlog-u_ID/config/etc/group](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/05_lastlog-u_ID/config/etc/group)
- **Purpose:** Static `/etc/group` fixture for a `shadow` test scenario (`lastlog` with `-u ID`), defining group-name to GID/member mappings.
- **Important symbols/config:** Standard system groups (`root`, `daemon`, `nogroup`), app/service groups (`www-data`, `Debian-exim`), and test user group `foo:x:1000:`; `users:x:100:foo` gives `foo` supplemental membership.
- **Dependencies:** Must be parsed consistently with [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/05_lastlog-u_ID/config/etc/passwd) (primary GIDs) and optionally reconciled with [`gshadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/05_lastlog-u_ID/config/etc/gshadow).
- **Integration role:** Provides name/GID resolution context for account-oriented tooling in the test harness; impacts identity lookups and membership expansion.
- **Risks:** Intentional-looking inconsistencies exist (for example `tty`/`users` membership differences vs `gshadow`), and missing group entries for some primary GIDs in `passwd` (`1001`, `1002`) can expose parser/error-path behavior.
- **Study notes:** Useful for validating how the tested code handles partial or conflicting group metadata rather than idealized `/etc/group` data.

### [sources/base-system/shadow/tests/log/lastlog/05_lastlog-u_ID/config/etc/gshadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/05_lastlog-u_ID/config/etc/gshadow)
- **Purpose:** Secure group metadata fixture (`/etc/gshadow`) paired with `group` for authorization/member-admin semantics.
- **Important symbols/config:** Predominantly locked entries (`*`), with explicit admin/member cases like `fax:*:foo:foo`, `cdrom:*:foo:foo`; `crontab` and `Debian-exim` use `x` placeholder.
- **Dependencies:** Semantically paired with [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/05_lastlog-u_ID/config/etc/group); consumers may merge or prefer one source depending on tool behavior.
- **Integration role:** Exercises code paths that parse admin/member fields and handle divergence from plain group membership.
- **Risks:** Deliberate mismatch with `group` (for example `tty`, `users`, `cdrom`) can cause nondeterministic expectations if test logic assumes strict file parity.
- **Study notes:** Good fixture for studying precedence rules between `group` and `gshadow` in shadow-utils and related NSS/file backends.

### [sources/base-system/shadow/tests/log/lastlog/05_lastlog-u_ID/config/etc/passwd](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/05_lastlog-u_ID/config/etc/passwd)
- **Purpose:** `/etc/passwd` fixture defining account identities, UIDs/GIDs, homes, and login shells for the test.
- **Important symbols/config:** Includes system users plus test users `foo` (UID/GID 1000), `bar` (1001), `baz` (1002); `Debian-exim` has `/bin/false`; `nobody` maps to `65534:65534`.
- **Dependencies:** Cross-referenced by [`shadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/05_lastlog-u_ID/config/etc/shadow) for password state and by [`group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/05_lastlog-u_ID/config/etc/group) for primary/supplemental group consistency.
- **Integration role:** Primary source for UID-targeted operations (`-u ID` behavior likely keys off this file for ID-to-name selection/range handling).
- **Risks:** Primary GIDs `1001`/`1002` have no visible matching group entries here; this can intentionally test robustness but may obscure failures if assumptions require complete group coverage.
- **Study notes:** Presence of mixed shell types and sparse gecos fields helps test non-interactive/service-account handling in account enumeration logic.

### [sources/base-system/shadow/tests/log/lastlog/05_lastlog-u_ID/config/etc/shadow](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/05_lastlog-u_ID/config/etc/shadow)
- **Purpose:** `/etc/shadow` fixture for password/aging state tied to `passwd` accounts.
- **Important symbols/config:** `root` has an actual MD5-crypt hash (`$1$...`), many system users use `*` (non-login), and test users (`bar`, `foo`, `baz`) plus `Debian-exim` use `!` (locked); common aging tuple `12977:0:99999:7`.
- **Dependencies:** Must align by username with [`passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/log/lastlog/05_lastlog-u_ID/config/etc/passwd); tooling may combine account existence from `passwd` with lock state from `shadow`.
- **Integration role:** Enables testing of behavior differences among valid hash, disabled (`*`), and locked (`!`) account states while resolving users by UID.
- **Risks:** Real-looking root hash in test data can be mistaken for production-like credential material; legacy MD5 format is weak and should remain strictly fixture-only.
- **Study notes:** This file is valuable for checking whether `lastlog`-adjacent logic improperly depends on password usability when it should focus on account identity/log records.

