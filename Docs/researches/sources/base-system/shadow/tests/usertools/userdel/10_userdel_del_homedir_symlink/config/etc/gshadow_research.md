# Research: sources/base-system/shadow/tests/usertools/userdel/10_userdel_del_homedir_symlink/config/etc/gshadow

Source group: `group-008014-c01ac2312528`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Group database fixture for `userdel` test `10_userdel_del_homedir_symlink`; defines primary/supplementary group mapping during account deletion behavior checks.
- **Important symbols/config:**
  - `users:x:100:foo` makes `foo` a supplementary member of `users`.
  - `foo:x:1000:` defines `foo`’s primary group (GID 1000), matching `passwd`.
  - Standard system groups (`root`, `daemon`, `nogroup`, etc.) provide realistic baseline.
- **Dependencies:** Must stay consistent with `passwd` (user ↔ primary GID) and `gshadow` (group names aligned).
- **Integration role:** `userdel` should remove user membership references from group data when deleting `foo`.
- **Risks/edge cases:** If `foo` remains in `users` after deletion, test should catch stale membership cleanup bugs.
- **Study notes:** This file is mainly about membership integrity, not password policy.

### `config/etc/gshadow`
- **Purpose:** Secure group database counterpart to `group` for the same fixture.
- **Important symbols/config:**
  - Most groups use `*` (no usable group password).
  - `crontab:x::` and `Debian-exim:x::` use `x` placeholders, reflecting split metadata conventions.
  - `foo:*::` exists for the user’s private group.
- **Dependencies:** Group names must match `group` 1:1 for parser consistency in shadow tools.
- **Integration role:** Ensures `userdel`/group maintenance paths handle both `group` and `gshadow` coherently.
- **Risks/edge cases:** Drift between `group` and `gshadow` entries can produce inconsistent deletion outcomes or parser failures.
- **Study notes:** No explicit admins/members are set here; membership signal is primarily in `group`.

### `config/etc/passwd`
- **Purpose:** Account database fixture defining login shell, home, UID/GID, including target user `foo`.
- **Important symbols/config:**
  - `foo:x:1000:1000::/home/foo:/bin/false` is the deletion target; home path is central to symlink-home deletion test intent.
  - System accounts provide realistic noise and coverage.
  - `Debian-exim`/`foo` shells set to `/bin/false` (non-login service-style behavior).
- **Dependencies:** `foo` UID/GID and name must align with `group`, `shadow`; home path interacts with filesystem fixture (not shown here).
- **Integration role:** Primary source `userdel` reads to locate account record and home directory.
- **Risks/edge cases:** Wrong home path or GID mismatch would invalidate symlink-home behavior assertions.
- **Study notes:** The symlink safety logic under test is implied by directory field `/home/foo`.

### `config/etc/shadow`
- **Purpose:** Password-aging/auth fixture paired with `passwd`; ensures account exists in shadow DB for deletion flow.
- **Important symbols/config:**
  - `foo:!:` indicates locked password for `foo`.
  - Most service/system users have `*` (non-authenticating), root has real hash.
  - Aging fields (`12977`, `0:99999:7`) are consistent baseline values.
- **Dependencies:** Entry names must match `passwd`; deletion must remove corresponding shadow record.
- **Integration role:** Validates that `userdel` cleans authentication metadata, not just `passwd/group`.
- **Risks/edge cases:** Orphaned shadow entry after user deletion is a common integrity bug this fixture can expose.
- **Study notes:** Password state is not the behavioral focus; record presence and cleanup are.

