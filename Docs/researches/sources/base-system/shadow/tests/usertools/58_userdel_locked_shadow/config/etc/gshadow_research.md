# Research: sources/base-system/shadow/tests/usertools/58_userdel_locked_shadow/config/etc/gshadow

Source group: `group-007539-c82322ec74af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/58_userdel_locked_shadow/config/etc/group`
- **Purpose**: Seed `/etc/group` for a `userdel` test fixture involving user `foo`.
- **Important symbols/config**:
  - Standard system groups plus local user group `foo:x:1000:`.
  - `foo` appears as a supplementary member in several groups (`adm`, `lp`, `fax`, `floppy`, `users`).
  - Mixed low GIDs (system) and high GID (`1000`) for regular user patterning.
- **Dependencies / integration role**:
  - Must align with `passwd` primary GID mapping (`foo` uses GID `1000` there).
  - Cross-checked with `gshadow` for membership/administration consistency during account deletion.
- **Risks**:
  - Membership mismatches vs `gshadow` can produce edge behavior in cleanup logic.
  - Presence of many supplementary memberships increases chance of partial-removal bugs.
- **Study notes**:
  - Focus on whether `userdel` removes `foo` from all group member lists and handles private group `foo`.

### `sources/base-system/shadow/tests/usertools/58_userdel_locked_shadow/config/etc/gshadow`
- **Purpose**: Companion secure group database for the same fixture.
- **Important symbols/config**:
  - Most entries use `*` (group password disabled); some use `x` (`crontab`, `Debian-exim`).
  - `foo` appears in selected member/admin fields (e.g., `fax`, `cdrom`, `floppy`, `tty`).
  - Format includes both admin and member fields, relevant for deletion cleanup.
- **Dependencies / integration role**:
  - Mirrors `/etc/group` names; deletion paths should update both files.
  - Exercises tooling that parses `gshadow` independently from `group`.
- **Risks**:
  - Intentional asymmetries with `/etc/group` (e.g., `tty`, `users`) may expose sync assumptions.
  - Incorrect field handling (admin vs member) can leave stale `foo` references.
- **Study notes**:
  - Verify whether `userdel` cleans both admin and member columns, not just one.

### `sources/base-system/shadow/tests/usertools/58_userdel_locked_shadow/config/etc/passwd`
- **Purpose**: Account identity baseline including target user `foo`.
- **Important symbols/config**:
  - `foo:x:1000:1000::/home/foo:/bin/false` (non-shell login, UID/GID 1000).
  - Typical Debian-like system/service accounts included for realism.
  - `Debian-exim` and `foo` are non-login style users (`/bin/false`).
- **Dependencies / integration role**:
  - `foo` links to group `foo` via GID 1000 in `group`.
  - Account removal should coordinate with `shadow`, `group`, and `gshadow`.
- **Risks**:
  - If deletion logic treats non-login users differently, test may hit conditional paths.
  - UID/GID reuse assumptions can affect cleanup expectations.
- **Study notes**:
  - Check whether test expects only account removal or also group pruning for `foo`.

### `sources/base-system/shadow/tests/usertools/58_userdel_locked_shadow/config/etc/shadow`
- **Purpose**: Password-aging and lock-state fixture; central to “locked shadow” scenario.
- **Important symbols/config**:
  - `foo:!:` and `Debian-exim:!:` indicate locked password entries.
  - Most system accounts use `*` (not usable for password auth).
  - Standard aging fields present (`lastchg`, `min`, `max`, `warn`).
- **Dependencies / integration role**:
  - Must match usernames in `passwd`; `userdel` should remove `foo` entry even when locked.
  - Works with the test name to validate locked-account deletion behavior.
- **Risks**:
  - Implementations that special-case `!` as “preserve/skip” could leave orphan shadow rows.
  - Shadow parsing errors could mis-handle lock prefix and aging columns.
- **Study notes**:
  - Key assertion area: locked shadow state should not block full account deletion workflow.

