# Research: sources/base-system/shadow/tests/usertools/60_userdel_invalid_user/config/etc/gshadow

Source group: `group-007547-8259a2526873`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/60_userdel_invalid_user/config/etc/group`
- **Purpose**: Group database fixture for `userdel` invalid-user test scenario.
- **Important symbols/config**:
  - Standard system groups plus test user/group `foo:x:1000:`.
  - `foo` appears as a supplementary member in several groups (`adm`, `lp`, `fax`, `floppy`, `users`).
  - Uses classic `/etc/group` format: `name:passwd:GID:members`.
- **Dependencies**:
  - Must align with `passwd` (primary GIDs) and `gshadow` (secure group metadata).
  - Consumed by shadow-utils group lookup/removal logic during test execution.
- **Integration role**:
  - Provides membership graph to validate how `userdel` handles requested deletion when user identity is invalid/nonexistent for the specific test case.
- **Risks**:
  - Divergence with `gshadow` membership may produce behavior sensitive to parser precedence.
  - Mixed system/test entries can hide edge cases if test assertions are too broad.
- **Study notes**:
  - Track where `foo` appears before/after test to confirm cleanup/update semantics.

### `sources/base-system/shadow/tests/usertools/60_userdel_invalid_user/config/etc/gshadow`
- **Purpose**: Secure group metadata fixture paired with `group`.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Most entries locked with `*`; `crontab`/`Debian-exim` use `x`; `foo:*::`.
  - Contains memberships/admins for `foo` in some groups (e.g., `fax`, `cdrom`, `tty`) that do not fully mirror `group`.
- **Dependencies**:
  - Coupled to `/etc/group`; both are typically updated together by account-management tools.
- **Integration role**:
  - Exercises whether `userdel` and related helpers correctly handle gshadow-side references in invalid-user flows.
- **Risks**:
  - Inconsistencies vs `group` can trigger non-obvious outcomes depending on which file is authoritative in code paths.
- **Study notes**:
  - Compare `foo` references across both files to understand intended conflict/edge coverage.

### `sources/base-system/shadow/tests/usertools/60_userdel_invalid_user/config/etc/passwd`
- **Purpose**: User account fixture for the test environment.
- **Important symbols/config**:
  - Includes normal system accounts and test account `foo:x:1000:1000::/home/foo:/bin/false`.
  - `foo` has disabled shell (`/bin/false`), explicit UID/GID 1000.
  - `Debian-exim` and `nobody` provide additional non-login/system-account patterns.
- **Dependencies**:
  - Must match `shadow` entries for all listed users.
  - Primary GID links back to `group`.
- **Integration role**:
  - Source of truth for user existence/identity checks used by `userdel` test logic.
- **Risks**:
  - If test calls target malformed usernames, ambiguity can arise if fixture still contains similarly named valid entries.
- **Study notes**:
  - For invalid-user cases, confirm the attempted username is absent from this file while `foo` remains a control valid account.

### `sources/base-system/shadow/tests/usertools/60_userdel_invalid_user/config/etc/shadow`
- **Purpose**: Password-aging/authentication fixture corresponding to `passwd`.
- **Important symbols/config**:
  - Standard shadow fields with aging values (`lastchg`, `min`, `max`, `warn`).
  - Most system users locked (`*`), `Debian-exim` and `foo` set to `!` (disabled password login).
  - `root` has a hash entry; others are non-authenticating service accounts.
- **Dependencies**:
  - One-to-one account-name alignment with `passwd`.
  - Parsed by shadow-utils routines during account validation/deletion.
- **Integration role**:
  - Ensures `userdel` path is tested with realistic shadow states, not just minimal passwd-only fixtures.
- **Risks**:
  - Any mismatch with `passwd` usernames would shift failure mode from “invalid user argument” to DB inconsistency behavior.
- **Study notes**:
  - Verify tests distinguish “user not found” from “locked/disabled user” conditions (`*`/`!` are not nonexistence).

