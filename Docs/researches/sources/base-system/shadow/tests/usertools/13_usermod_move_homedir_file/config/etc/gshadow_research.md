# Research: sources/base-system/shadow/tests/usertools/13_usermod_move_homedir_file/config/etc/gshadow

Source group: `group-007359-6e9c6036310b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/13_usermod_move_homedir_file/config/etc/group`

- **Purpose**: Group database fixture for the `usermod` move-homedir test case.
- **Important symbols/configuration**:  
  - `users:x:100:foo` adds `foo` as a supplementary member of `users`.  
  - `foo:x:1000:` defines `foo`’s primary private group (GID 1000).  
  - Standard system groups are present to mimic a realistic Debian-like `/etc/group`.
- **Dependencies**: Must stay UID/GID-consistent with `passwd` (`foo` has primary GID `1000`) and semantically aligned with `gshadow`.
- **Integration role**: Provides supplementary/primary group context while `usermod` updates account/home metadata; helps ensure move-home behavior is tested in a non-minimal account DB.
- **Risks**: Potential inconsistency with `gshadow` member lists (e.g., `users` membership appears only here) can make behavior dependent on tool sync/merge logic.
- **Study notes**: Field format is `name:passwd_placeholder:gid:members`; `x` indicates shadowed group password storage in `/etc/gshadow`.

### FILE: `sources/base-system/shadow/tests/usertools/13_usermod_move_homedir_file/config/etc/gshadow`

- **Purpose**: Shadow group-password/admin database fixture paired with `/etc/group`.
- **Important symbols/configuration**:  
  - Most entries use `*` (locked/disabled group password).  
  - `crontab:x::` and `Debian-exim:x::` are notable non-`*` values in the password field.  
  - `foo:*::` exists, but member/admin lists are empty.
- **Dependencies**: Complements `/etc/group`; tools may reconcile admin/member info across both files.
- **Integration role**: Ensures `usermod` and related shadow utilities operate with both visible and shadow group databases present.
- **Risks**: Divergence from `/etc/group` membership (e.g., `users` has `foo` in `group` but empty in `gshadow`) may expose sync edge cases or brittle expectations.
- **Study notes**: Format is `group:passwd:admins:members`; absence of members here does not necessarily mean absence in `/etc/group`.

### FILE: `sources/base-system/shadow/tests/usertools/13_usermod_move_homedir_file/config/etc/passwd`

- **Purpose**: Primary account database fixture for the test.
- **Important symbols/configuration**:  
  - Target account: `foo:x:1000:1000::/home/foo:/bin/false`.  
  - Home path `/home/foo` is the key datum for move-homedir behavior.  
  - Shell `/bin/false` indicates non-login test user.  
  - Realistic baseline system users included.
- **Dependencies**:  
  - `foo` UID/GID must match `group` (`foo` group GID 1000).  
  - Password state for all users is delegated to `shadow`.
- **Integration role**: This is the authoritative source for username, UID/GID, and home directory that `usermod` reads/updates.
- **Risks**: If home path or GID drifts from related fixtures/filesystem setup, move-home assertions can fail for reasons unrelated to `usermod`.
- **Study notes**: Format is `name:passwd_placeholder:uid:gid:gecos:home:shell`; here the home field is the central test trigger.

### FILE: `sources/base-system/shadow/tests/usertools/13_usermod_move_homedir_file/config/etc/shadow`

- **Purpose**: Password-aging/authentication shadow database fixture.
- **Important symbols/configuration**:  
  - `foo:!:` and `Debian-exim:!:` indicate locked passwords.  
  - Most system accounts use `*` (non-login/disabled auth).  
  - `root` has an actual hash (`$1$...`, MD5-crypt style).
- **Dependencies**: Paired with `/etc/passwd` entries by username; required when passwd field is `x`.
- **Integration role**: Keeps authentication state realistic while allowing `usermod` home operations to be tested without interactive login semantics.
- **Risks**: Presence of an old-style root hash is fine for fixture realism but should remain test-only data; accidental reuse outside isolated tests would be unsafe.
- **Study notes**: Format is `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; for this case, password lock markers (`!`, `*`) are more relevant than aging values.

