# Research: sources/base-system/shadow/tests/usertools/37_Debian_Bug_470745/config/etc/gshadow

Source group: `group-007455-0fd2f926b0db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/37_Debian_Bug_470745/config/etc/group`
- **Purpose:** Test fixture for UNIX group database (`/etc/group`) in a Shadow test case tied to Debian bug 470745.
- **Important symbols/config:** Standard 4-field entries `name:x:GID:members`; includes system groups plus test users/groups (`foo`, `foo2`), with deliberate membership patterns (for example `adm`, `lp`, `users`, `fax`, `floppy`).
- **Dependencies:** Must be interpreted alongside matching `passwd` (for user existence), `gshadow` (secure/admin/member metadata), and tools under Shadow user/group utilities.
- **Integration role:** Serves as baseline input for parser/synchronization behavior when group membership exists here but may differ in `gshadow`.
- **Risks/edge cases:** Inconsistencies vs `gshadow` are present (for example `users` has `foo` here but empty members there), which is likely intentional for regression coverage; brittle if tests assume strict parity.
- **Study notes:** Focus on group-member reconciliation logic and how tools prioritize `/etc/group` vs `/etc/gshadow` when they diverge.

### `sources/base-system/shadow/tests/usertools/37_Debian_Bug_470745/config/etc/gshadow`
- **Purpose:** Companion secure group database fixture (`/etc/gshadow`) for the same regression scenario.
- **Important symbols/config:** 4-field format `group:password:admins:members`; mostly `*` locks, with notable entries (`fax`, `cdrom`) using both admin/member fields; `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Coupled directly to `/etc/group` by group names; consumed by Shadow tools that maintain group security/admin/member metadata.
- **Integration role:** Exercises merge/sync behavior between visible group membership (`group`) and secure membership/admin lists (`gshadow`).
- **Risks/edge cases:** Multiple mismatches against `/etc/group` (for example `tty`, `users`, `floppy`) can trigger subtle behavior differences across commands (`gpasswd`, `grpck`, `groupmod`-style flows).
- **Study notes:** Track whether test expects normalization, warning, or preservation of divergence; check admin vs member semantics separately.

### `sources/base-system/shadow/tests/usertools/37_Debian_Bug_470745/config/etc/passwd`
- **Purpose:** User account fixture (`/etc/passwd`) defining identities, UIDs/GIDs, homes, and shells for the regression test.
- **Important symbols/config:** Includes root/system accounts plus test accounts `foo` (1000) and `foo2` (1001); many service shells are `/bin/sh`, test users and `Debian-exim` use `/bin/false`.
- **Dependencies:** Must align with `shadow` (password/aging) and `group` (primary GID existence and supplementary membership resolution).
- **Integration role:** Provides canonical user set that group utilities reference when validating memberships and ownership fields.
- **Risks/edge cases:** Presence of users with non-login shells and mixed system/user UID ranges can expose assumptions in account filtering logic.
- **Study notes:** Verify UID/GID cross-links (`foo`↔GID 1000, `foo2`↔1001) and check how missing/extra supplementary memberships are handled.

### `sources/base-system/shadow/tests/usertools/37_Debian_Bug_470745/config/etc/shadow`
- **Purpose:** Secure password/aging fixture (`/etc/shadow`) paired with `passwd` for account state in the regression case.
- **Important symbols/config:** Root has an MD5-style hash (`$1$...`), many system accounts use `*` (disabled), while `Debian-exim`, `foo`, `foo2` use `!` (locked); aging fields mostly `12977:0:99999:7`.
- **Dependencies:** Name alignment with `passwd` is required; Shadow tools read both files together for authentication/account validity semantics.
- **Integration role:** Ensures test environment includes realistic lock/disable combinations while group-related tools operate.
- **Risks/edge cases:** Different lock markers (`*` vs `!`) may be interpreted differently by some tooling; stale/legacy hash format can affect portability expectations.
- **Study notes:** Confirm whether the target bug path actually reads shadow state or only needs user existence; if not, this file may still be required for full NSS-style consistency.

