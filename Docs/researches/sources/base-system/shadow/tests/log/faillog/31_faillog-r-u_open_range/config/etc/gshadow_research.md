# Research: sources/base-system/shadow/tests/log/faillog/31_faillog-r-u_open_range/config/etc/gshadow

Source group: `group-006414-6d552e65c8d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Static group database fixture for a `shadow` test case (`faillog ... -r -u ...` path suggests UID-range reset behavior is under test).
- **Important symbols/config:** Standard `name:x:GID:members` records; includes core system groups plus custom principals (`foo` group at GID 1000, `users` group with member `foo`).
- **Dependencies:** Consumed with `/etc/passwd` (primary GID resolution) and `/etc/gshadow` (secure group metadata).
- **Integration role:** Provides group namespace realism for chroot/test-root account operations while faillog logic iterates users/ranges.
- **Risks/oddities:** `passwd` users `bar` (GID 1001) and `baz` (GID 1002) have no matching groups here; this is likely intentional but can trigger lookup edge cases.
- **Study notes:** Compare membership/admin parity against `gshadow` to identify intentional mismatch coverage.

### `config/etc/gshadow`
- **Purpose:** Secure group metadata fixture (`group:passwd:admins:members`) paired with `group`.
- **Important symbols/config:** Most entries use `*` (non-usable group password); some use `x` (`crontab`, `Debian-exim`), and selected groups encode admins/members (`fax`, `cdrom`, `floppy`, etc.).
- **Dependencies:** Must align by group name with `/etc/group`; parsed by shadow/group-management codepaths.
- **Integration role:** Exercises parser/consistency handling when supplemental group control data differs from plain group file.
- **Risks/oddities:** Multiple membership mismatches vs `/etc/group` (e.g., `tty`, `cdrom`, `users`); mixed `*` vs `x` password markers may intentionally stress validation behavior.
- **Study notes:** Track whether the test expects tolerant behavior or explicit diagnostics for `group`/`gshadow` divergence.

### `config/etc/passwd`
- **Purpose:** User account fixture (`login:x:UID:GID:GECOS:home:shell`) used to define UID space for range-based `faillog -u`.
- **Important symbols/config:** Custom users: `foo` UID 1000, `bar` UID 1001, `baz` UID 1002; system accounts included; `Debian-exim` has `/bin/false`; entry order is non-monotonic by UID.
- **Dependencies:** Linked to `/etc/shadow` by login name and `/etc/group` by primary GID.
- **Integration role:** Primary source for user/range targeting; faillog range syntax accepts login, UID, or UID ranges, so this file controls which identities are in scope.
- **Risks/oddities:** Primary GIDs 1001/1002 are unresolved in `group`; non-sorted layout can expose assumptions in iteration/range code.
- **Study notes:** Verify whether test assertions rely on numeric UID range semantics rather than file order.

### `config/etc/shadow`
- **Purpose:** Password-aging/auth state fixture (`login:passwd:lastchg:min:max:warn:inactive:expire:flag`) for users in `passwd`.
- **Important symbols/config:** `root` has a real hash (`$1$...` MD5 style); many system accounts use `*`; `bar`/`Debian-exim` use `!` (locked); `foo`=`a` and `baz`=`b` are minimal password-field values.
- **Dependencies:** Must name-match `/etc/passwd`; read by auth/account utilities in the same shadow test environment.
- **Integration role:** Even if faillog primarily touches `/var/log/faillog`, this file establishes realistic account lock/password states in the same test root.
- **Risks/oddities:** Simplified/nonstandard-looking password fields (`a`, `b`) may be deliberate fixtures and can expose strict/lenient parser differences.
- **Study notes:** Confirm whether this case is purely faillog counter-reset scope or also intended to ensure unrelated auth metadata does not interfere.

