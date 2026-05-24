# Research: sources/base-system/shadow/tests/usertools/usermod/49_usermod_change_gid+move_homedir_other_device/config/etc/gshadow

Source group: `group-008209-7576044f3cab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/49_usermod_change_gid+move_homedir_other_device/config/etc/group`
- **Purpose**: Seed `/etc/group` state for a `usermod` test scenario focused on changing primary GID and moving home across devices.
- **Important symbols/config**:
  - `users:x:100:foo` gives `foo` supplementary membership in `users` (GID 100).
  - `foo:x:1000:` and `bar:x:1001:` define standalone groups.
  - Standard system groups are present to emulate a realistic distro baseline.
- **Dependencies**:
  - Must stay consistent with `/etc/gshadow` group-name set.
  - `foo` must match `/etc/passwd` user entry for membership logic.
- **Integration role**:
  - Provides group database input to `usermod` during test execution.
  - Enables validation of group/GID-related side effects after modification.
- **Risks**:
  - `bar` group exists without a matching passwd user; valid, but test logic must not assume 1:1 user/group pairs.
  - Membership/state drift vs `gshadow` would invalidate test assumptions.
- **Study notes**:
  - Track whether `foo` remains in supplementary `users` after primary GID change (depends on test flags).

### FILE: `sources/base-system/shadow/tests/usertools/usermod/49_usermod_change_gid+move_homedir_other_device/config/etc/gshadow`
- **Purpose**: Companion secure group database for the same fixture.
- **Important symbols/config**:
  - Group names mirror `/etc/group`.
  - Most entries use `*` (locked/no usable group password); `crontab` and `Debian-exim` use `x`.
  - `foo:*::` and `bar:*::` are present, aligning with group definitions.
- **Dependencies**:
  - Parsed together with `/etc/group` by shadow tools.
  - Name-level consistency with `/etc/group` is required.
- **Integration role**:
  - Ensures `usermod` runs in an environment with both group files present and structurally valid.
- **Risks**:
  - Any missing/extra group names vs `/etc/group` can trigger tool errors or undefined fixture behavior.
- **Study notes**:
  - No explicit admins/members listed here; supplementary membership is coming from `/etc/group`.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/49_usermod_change_gid+move_homedir_other_device/config/etc/passwd`
- **Purpose**: Seed account database for test user identity and home-path behavior.
- **Important symbols/config**:
  - Target-like account: `foo:x:1000:1000::/home/foo:/bin/false`.
  - `foo` primary GID starts at `1000` (matching `group` entry `foo:x:1000:`).
  - Realistic system accounts included; `nobody` and service users present.
- **Dependencies**:
  - `foo` user must align with `/etc/shadow` (`foo` auth entry exists) and `/etc/group` (`foo` primary/supplementary context).
- **Integration role**:
  - Baseline for `usermod` updates to primary GID and potentially home directory path metadata.
- **Risks**:
  - If test expects a `bar` user, it is absent here (only `bar` group exists).
  - Shell is `/bin/false`, so no login/session side effects are expected from this fixture alone.
- **Study notes**:
  - Verify in test driver whether `-g` and `-m/-d` are used and what post-state is asserted in passwd + filesystem.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/49_usermod_change_gid+move_homedir_other_device/config/etc/shadow`
- **Purpose**: Seed secure password-aging/auth state for accounts in passwd fixture.
- **Important symbols/config**:
  - `foo:!:` indicates locked password for `foo`.
  - Root has a hash; many system users have `*` (disabled), `Debian-exim` has `!`.
  - Aging fields are populated uniformly (`...:0:99999:7:::`, with date values like `12977`).
- **Dependencies**:
  - Must contain entries corresponding to passwd users (notably `foo`).
- **Integration role**:
  - Lets shadow utilities operate with complete account DB set, even though password auth is not central to GID/home move logic.
- **Risks**:
  - passwd/shadow entry mismatch would break account operations in tooling.
- **Study notes**:
  - Since `foo` is locked, this fixture isolates account-management behavior from interactive authentication concerns.

