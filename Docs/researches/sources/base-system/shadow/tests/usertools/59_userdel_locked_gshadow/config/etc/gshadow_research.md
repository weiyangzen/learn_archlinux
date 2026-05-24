# Research: sources/base-system/shadow/tests/usertools/59_userdel_locked_gshadow/config/etc/gshadow

Source group: `group-007543-4a6aa07e1bba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/59_userdel_locked_gshadow/config/etc/group`
- **Purpose:** Baseline `/etc/group` fixture for a `userdel` test scenario involving user `foo`.
- **Important symbols/config:**
  - Group format: `name:passwd_placeholder:GID:members`.
  - `foo` exists as a primary group (`foo:x:1000:`) and appears in supplemental groups (`adm`, `lp`, `fax`, `floppy`, `users`).
  - System/default groups are mostly Debian-like baseline entries.
- **Dependencies:** Must align with `passwd` (`foo` has GID `1000`) and be cross-checked against `gshadow` membership/admin lists.
- **Integration role:** Input state used to verify whether `userdel` cleans group memberships and possibly user-private group handling.
- **Risks:** Intentional inconsistencies with `gshadow` can hide regressions if test assertions only inspect one file.
- **Study notes:** Track `foo` across all group member fields before/after deletion; confirm behavior for both supplemental memberships and group `foo` itself.

### `sources/base-system/shadow/tests/usertools/59_userdel_locked_gshadow/config/etc/gshadow`
- **Purpose:** Secure group metadata fixture paired with `/etc/group` for the same `userdel` test.
- **Important symbols/config:**
  - Format: `group:passwd:admins:members`.
  - Most groups use `*` (no usable group password); `crontab` and `Debian-exim` use `x`.
  - `foo` appears in admin/member positions for some groups (`fax`, `cdrom`) and as member/admin in others; some entries differ from `/etc/group` (likely intentional for robustness).
- **Dependencies:** Must be interpreted together with `/etc/group`; test behavior likely checks synchronized edits.
- **Integration role:** Exercises `userdel` cleanup logic for gshadow admin/member fields, not just classic group member lists.
- **Risks:** Mixed representations (`*`, `x`, empty fields) can trigger parser/normalization edge cases.
- **Study notes:** Validate that `foo` is removed from both admin and member columns where present; check whether untouched groups preserve exact formatting.

### `sources/base-system/shadow/tests/usertools/59_userdel_locked_gshadow/config/etc/passwd`
- **Purpose:** Account database fixture defining users, UIDs/GIDs, shells, and home dirs for the test.
- **Important symbols/config:**
  - `foo:x:1000:1000::/home/foo:/bin/false` indicates the target account with non-login shell.
  - Standard system accounts plus service account `Debian-exim`.
  - Primary-group linkage: `foo` → GID `1000` (`group` file has matching `foo` group).
- **Dependencies:** Coupled with `/etc/shadow` for lock state and with `/etc/group` for GID/member integrity.
- **Integration role:** Provides the user record that `userdel` should remove.
- **Risks:** If UID/GID mapping drifts from other fixture files, test failures may be ambiguous (deletion vs consistency issue).
- **Study notes:** Confirm expected deletion scope: user entry removal plus any related group cleanup paths triggered by GID 1000.

### `sources/base-system/shadow/tests/usertools/59_userdel_locked_gshadow/config/etc/shadow`
- **Purpose:** Password-aging and lock-state fixture for accounts in the test.
- **Important symbols/config:**
  - Format: `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - `foo:!:` and `Debian-exim:!:` are locked accounts.
  - Many system users use `*` (disabled login), root has a real hash.
- **Dependencies:** Must match usernames from `/etc/passwd`; lock state is central to the `locked` test scenario.
- **Integration role:** Ensures `userdel` behavior is validated when target account is locked, not active.
- **Risks:** Lock-marker semantics (`!` vs `*`) are implementation-sensitive; tests may break across parser behavior changes.
- **Study notes:** Verify that lock state does not block deletion/cleanup logic; ensure only target user is removed and unrelated locked accounts remain intact.

