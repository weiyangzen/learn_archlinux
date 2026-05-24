# Research: sources/base-system/shadow/tests/usertools/25_usermod-G_locked_group/config/etc/gshadow

Source group: `group-007407-6ad7c4ab9a19`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/25_usermod-G_locked_group/config/etc/group`
- **Purpose**: Primary `/etc/group` fixture for a `usermod -G` test case focused on locked-group behavior.
- **Important symbols/config**:
  - Standard `name:x:GID:member1,member2` format.
  - Test user `foo` appears in multiple supplementary groups (`adm`, `lp`, `fax`, `floppy`, `users`) and has its own primary group `foo:x:1000:`.
  - System groups and Debian-style IDs are preserved (`nogroup:65534`, `Debian-exim:102`).
- **Dependencies**:
  - Must align with `/etc/passwd` for primary GID ownership (`foo` uses GID 1000).
  - Must be cross-consistent with `/etc/gshadow` group names and membership/admin semantics.
- **Integration role**:
  - Baseline group membership input that `usermod` mutates/validates in test execution.
- **Risks**:
  - Membership mismatches with `gshadow` can produce behavior differences depending on tool sync logic.
  - Assumes parser tolerates legacy/realistic full system group set.
- **Study notes**:
  - Focus on how `foo` membership changes are expected after `usermod -G`.
  - Compare line-by-line with `gshadow` to see what inconsistency is intentional in this test.

### `sources/base-system/shadow/tests/usertools/25_usermod-G_locked_group/config/etc/gshadow`
- **Purpose**: Secure group database fixture (`/etc/gshadow`) paired with the `group` file for locked-group edge testing.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Most entries use `*` in password field (locked/no group password usage).
  - Some entries use `x` (`crontab`, `Debian-exim`), which is atypical and likely intentional for edge coverage.
  - `foo` appears as admin/member in some groups (`fax`, `cdrom`) and member in others (`tty`, `floppy`) independent of `group` file state.
- **Dependencies**:
  - Must share group namespace with `/etc/group`.
  - Interacts with `usermod` and shadow suite code paths that reconcile group/gshadow membership.
- **Integration role**:
  - Drives lock-state/admin/member handling during supplementary-group operations.
- **Risks**:
  - Intentional inconsistencies versus `/etc/group` can hide whether failures come from lock handling or sync logic.
  - Tools that strictly enforce `group`/`gshadow` parity may behave differently than tolerant implementations.
- **Study notes**:
  - Key test signal is likely how locked password markers affect `usermod -G` outcomes, not just membership text edits.

### `sources/base-system/shadow/tests/usertools/25_usermod-G_locked_group/config/etc/passwd`
- **Purpose**: Account identity fixture (`/etc/passwd`) for users referenced in group operations.
- **Important symbols/config**:
  - Test subject: `foo:x:1000:1000::/home/foo:/bin/false`.
  - `foo` is a non-login-style account (`/bin/false`), reducing side effects unrelated to group logic.
  - Includes realistic system/service users and matching UIDs/GIDs.
- **Dependencies**:
  - Links to `/etc/shadow` for password lock/auth state.
  - Links to `/etc/group` for primary GID and supplementary assignments.
- **Integration role**:
  - Provides canonical user/GID mapping used by `usermod` when applying `-G`.
- **Risks**:
  - If UID/GID assumptions change in tests, this fixture can silently break expected membership resolution.
- **Study notes**:
  - Confirm `foo` primary group remains `1000` while supplementary groups are manipulated.

### `sources/base-system/shadow/tests/usertools/25_usermod-G_locked_group/config/etc/shadow`
- **Purpose**: Password/auth-state fixture (`/etc/shadow`) aligned with passwd users.
- **Important symbols/config**:
  - `foo:!:` and `Debian-exim:!:` indicate locked passwords.
  - Most system users use `*` (non-login/disabled password auth).
  - `root` has an actual hash; aging fields are populated (`lastchg:min:max:warn` style).
- **Dependencies**:
  - One-to-one user name alignment with `/etc/passwd`.
  - Indirectly relevant to `usermod` behavior if account lock state gates certain operations.
- **Integration role**:
  - Ensures account lock/auth context is realistic while testing group modification paths.
- **Risks**:
  - Legacy hash format/value and aging numbers are fixture-specific; brittle if test logic starts validating auth metadata more strictly.
- **Study notes**:
  - For this work item, shadow likely provides environmental realism; primary behavior under test remains group/gshadow handling.

