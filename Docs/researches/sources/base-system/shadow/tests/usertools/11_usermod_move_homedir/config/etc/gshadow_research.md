# Research: sources/base-system/shadow/tests/usertools/11_usermod_move_homedir/config/etc/gshadow

Source group: `group-007351-d9483acfdcb0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/11_usermod_move_homedir/config/etc/group`

- **Purpose**: Static test fixture for group database during `usermod` home-directory move tests.
- **Important symbols/config**:
  - `users:x:100:foo` makes `foo` a supplementary member of group `users` (GID 100).
  - `foo:x:1000:` defines `foo`’s primary private group (GID 1000).
  - Mostly Debian-like baseline system groups to simulate realistic `/etc/group`.
- **Dependencies**:
  - Must align with `passwd` (`foo` has primary GID 1000).
  - Should stay consistent with `gshadow` group names.
- **Integration role**: Lets test assert that `usermod` home move does not corrupt group memberships/IDs.
- **Risks**:
  - Duplicate or mismatched GIDs across fixtures can create false failures.
  - Membership (`users` containing `foo`) may affect test outcomes if assumptions change.
- **Study notes**: Key check is whether `foo` keeps correct primary + supplementary groups after move operations.

## `sources/base-system/shadow/tests/usertools/11_usermod_move_homedir/config/etc/gshadow`

- **Purpose**: Companion secure group database fixture for the same test scenario.
- **Important symbols/config**:
  - One entry per group, matching `/etc/group` names.
  - `*`/`x` placeholders indicate locked or managed group passwords; no admin/member lists populated.
- **Dependencies**:
  - Name-level parity with `group` is required.
- **Integration role**: Ensures tools touching account metadata can run with both group backends present.
- **Risks**:
  - Any name mismatch vs `/etc/group` can break parser/consistency checks.
- **Study notes**: Minimal data here implies test focus is user/home movement, not gshadow membership semantics.

## `sources/base-system/shadow/tests/usertools/11_usermod_move_homedir/config/etc/passwd`

- **Purpose**: User account fixture defining identities and home paths before `usermod -m` behavior is exercised.
- **Important symbols/config**:
  - `foo:x:1000:1000::/home/foo:/bin/false` is the target user: UID/GID 1000, home `/home/foo`.
  - System/service users provide realistic noise and parser coverage.
- **Dependencies**:
  - GID references must exist in `group`.
  - Account names should exist in `shadow`.
- **Integration role**: Primary source for home directory path that `usermod` is expected to rewrite/move.
- **Risks**:
  - Hardcoded UID/GID and path assumptions can fail in altered fixture environments.
  - Non-login shell (`/bin/false`) may affect tests that accidentally assume interactive users.
- **Study notes**: `foo` is intentionally simple (empty gecos, locked in shadow) to isolate filesystem/home-move behavior.

## `sources/base-system/shadow/tests/usertools/11_usermod_move_homedir/config/etc/shadow`

- **Purpose**: Password-aging/authentication fixture paired with `passwd`.
- **Important symbols/config**:
  - `foo:!:` indicates locked password for `foo`.
  - Common aging fields (`12977`, `0:99999:7`) are uniform across most accounts.
  - `root` has a real hash; others mostly locked (`*`/`!`).
- **Dependencies**:
  - One-to-one username coverage with `passwd`.
- **Integration role**: Preserves full account database realism while the test manipulates user metadata/home paths.
- **Risks**:
  - Username drift vs `passwd` causes shadow lookup errors.
  - Aging defaults may influence unrelated auth tests if reused broadly.
- **Study notes**: Authentication state is mostly inert; this file mainly prevents failures from missing shadow entries during usermod operations.

