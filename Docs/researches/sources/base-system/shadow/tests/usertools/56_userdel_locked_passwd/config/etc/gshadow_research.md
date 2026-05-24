# Research: sources/base-system/shadow/tests/usertools/56_userdel_locked_passwd/config/etc/gshadow

Source group: `group-007531-f316a04dd6bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/56_userdel_locked_passwd/config/etc/group`
- **Purpose:** Group database fixture for a `userdel` test case targeting a user with locked password (`foo`).
- **Important symbols/configuration:**
  - `foo:x:1000:` defines the primary group for user `foo`.
  - Supplemental memberships include `adm`, `lp`, `fax`, `floppy`, `users`.
  - Mix of system groups (`root`, `daemon`, `nogroup`, etc.) gives realistic baseline.
- **Dependencies:** Must align with `/etc/passwd` GIDs and partially with `/etc/gshadow`.
- **Integration role:** `userdel` should remove `foo` user and potentially clean group memberships depending on tool behavior/options.
- **Risks/edge cases:**
  - Membership cleanup correctness across many groups.
  - Inconsistencies vs `gshadow` can expose precedence/sync handling bugs.
- **Study notes:** Verify whether test asserts only account deletion or also supplemental group pruning.

### `sources/base-system/shadow/tests/usertools/56_userdel_locked_passwd/config/etc/gshadow`
- **Purpose:** Secure group database fixture paired with `/etc/group`.
- **Important symbols/configuration:**
  - Most entries use `*` (no usable group password).
  - `crontab:x::` and `Debian-exim:x::` are unusual compared to `*`, useful for parser coverage.
  - `foo:*::` exists as secure entry for group `foo`.
- **Dependencies:** Parsed alongside `/etc/group`; member/admin fields should correspond logically.
- **Integration role:** Exercises how `userdel` handles secure-group metadata when deleting `foo`.
- **Risks/edge cases:**
  - Divergence from `/etc/group` (e.g., `tty`, `users`) may trigger synchronization-path behavior.
  - Potential stale member/admin references after deletion.
- **Study notes:** Check whether test expects strict consistency repair or only non-failure behavior.

### `sources/base-system/shadow/tests/usertools/56_userdel_locked_passwd/config/etc/passwd`
- **Purpose:** Account database fixture containing target user `foo`.
- **Important symbols/configuration:**
  - `foo:x:1000:1000::/home/foo:/bin/false` indicates non-login shell, normal UID/GID.
  - System/service accounts present for realism (`daemon`, `www-data`, `Debian-exim`, etc.).
  - `Debian-exim` and `foo` both map to locked passwords via `/etc/shadow`.
- **Dependencies:** UID/GID linkage to `/etc/group`; password state delegated to `/etc/shadow`.
- **Integration role:** Primary record removed by `userdel`; deletion logic should key off username/UID, not login shell.
- **Risks/edge cases:**
  - Handling of users with `/bin/false` and locked shadow entry.
  - Ensuring no accidental impact to similarly non-login service users.
- **Study notes:** Confirm whether home/mail spool removal is in scope for this fixture or separate options/tests.

### `sources/base-system/shadow/tests/usertools/56_userdel_locked_passwd/config/etc/shadow`
- **Purpose:** Password-aging/auth fixture confirming target account is locked.
- **Important symbols/configuration:**
  - `foo:!:` and `Debian-exim:!:` denote locked password hashes.
  - Most system users use `*` (non-authenticating).
  - `root` has an actual hash entry.
- **Dependencies:** Username alignment with `/etc/passwd`; consumed by shadow-aware tools.
- **Integration role:** Validates that `userdel` correctly deletes accounts even when password field is locked (`!`), not active hash.
- **Risks/edge cases:**
  - Misinterpretation of `!` vs `*` lock semantics could alter deletion path.
  - Aging fields are populated; parser must not choke on full 9-field records.
- **Study notes:** Focus on whether test specifically guards regression where locked-password accounts were previously skipped or mishandled.

