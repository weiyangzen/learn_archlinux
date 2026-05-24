# Research: sources/base-system/shadow/tests/cktools/grpck/32_grpck_sort_nis/config/etc/gshadow

Source group: `group-004929-869b325678d5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/32_grpck_sort_nis/config/etc/group`
- **Purpose**: Test fixture for `grpck` behavior with normal local groups plus NIS-style entries.
- **Important symbols/config**:
  - Standard group records: `name:x:GID:members`.
  - NIS markers at end: `+:::`, `+foo1:::`, `-foo2:` (include all, include specific, exclude specific).
  - Group list is not strictly sorted by name or GID, which is likely intentional for a sort/check test.
- **Dependencies**:
  - Should correspond to `gshadow` group names/password state.
  - Member `foo` in `users:x:100:foo` depends on user `foo` in `passwd`.
- **Integration role**: Primary input for `grpck` validation/sort logic, especially legacy NIS parsing paths.
- **Risks/anomalies**:
  - NIS lines are special-case syntax and easy to mishandle in sorting or validation.
  - `group` membership (`users` includes `foo`) appears not mirrored in `gshadow` members.
- **Study notes**: Check expected test output to see whether NIS entries must be preserved positionally or sorted with locals.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/32_grpck_sort_nis/config/etc/gshadow`
- **Purpose**: Companion shadow-group fixture for `grpck` consistency checks.
- **Important symbols/config**:
  - Format `name:passwd:admins:members`.
  - Mostly `*` (locked/no usable group password), with `x` for `crontab` and `Debian-exim`.
- **Dependencies**:
  - Group names should align with `/etc/group` local entries.
  - Used by `grpck` cross-file checks against `/etc/group`.
- **Integration role**: Secondary authority for secure group metadata during `grpck` test run.
- **Risks/anomalies**:
  - No NIS `+/-` entries here, while `/etc/group` has them; behavior depends on checker’s NIS handling rules.
  - Member lists are empty even where `/etc/group` has members (`users`).
- **Study notes**: Verify whether this test expects warnings/fixes for membership mismatch or ignores for this scenario.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/32_grpck_sort_nis/config/etc/passwd`
- **Purpose**: User account fixture providing identities referenced by group/shadow data.
- **Important symbols/config**:
  - Standard `passwd` format: `name:x:UID:GID:GECOS:home:shell`.
  - Mix of system users and test user `foo` (`UID/GID 1000`).
- **Dependencies**:
  - Should align with `/etc/shadow` usernames.
  - Primary group IDs should exist in `/etc/group` (e.g., `foo` GID `1000` exists).
- **Integration role**: Supports account existence and mapping checks during shadow tool tests.
- **Risks/anomalies**:
  - Minimal shells (`/bin/sh`, `/bin/false`) are expected in fixtures but can affect assumptions if reused elsewhere.
- **Study notes**: Useful baseline to confirm whether `grpck` test is purely group-focused or indirectly coupled to account presence.

### FILE: `sources/base-system/shadow/tests/cktools/grpck/32_grpck_sort_nis/config/etc/shadow`
- **Purpose**: Password-aging/security fixture paired with `passwd`.
- **Important symbols/config**:
  - Format: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `*` and `!` indicate locked/non-login passwords; root has a hash value.
- **Dependencies**:
  - Username set should match `/etc/passwd` exactly.
- **Integration role**: Provides realistic account security state for full shadow-suite test environment.
- **Risks/anomalies**:
  - Root hash is test data but still sensitive-style content; avoid treating as production credential.
- **Study notes**: For this `grpck` case, `shadow` is likely environmental support, not the direct subject, but confirms fixture coherence across account files.

