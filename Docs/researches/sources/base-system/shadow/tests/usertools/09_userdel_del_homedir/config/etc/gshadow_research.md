# Research: sources/base-system/shadow/tests/usertools/09_userdel_del_homedir/config/etc/gshadow

Source group: `group-007343-a56ea90103d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/09_userdel_del_homedir/config/etc/group`
- **Purpose**: Group database fixture for the `userdel` test case that deletes a user home directory.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, etc.) plus test-relevant entries:
  - `foo:x:1000:` defines primary group for test user `foo`.
  - `users:x:100:` and other common Debian-like groups keep fixture realistic.
- **Dependencies**:
  - Must align with `passwd` (`foo` has GID `1000`) and `gshadow` (matching group names).
- **Integration role**:
  - Lets the test validate account removal behavior without breaking unrelated group state.
  - Helps ensure `userdel` only removes user/account data expected by scenario.
- **Risks**:
  - If `foo` group entry is missing or GID mismatched, test may fail for wrong reason.
  - If fixture parsers expect strict ordering/format, edits can create false negatives.
- **Study notes**:
  - `group` line format: `name:passwd:GID:members`.
  - Empty members for `foo` indicates only primary-group linkage via `passwd`.

### `sources/base-system/shadow/tests/usertools/09_userdel_del_homedir/config/etc/gshadow`
- **Purpose**: Shadow-group companion fixture for `group`, used by shadow tools during user/group operations.
- **Important symbols/config**:
  - Most entries use `*` (locked/no usable group password).
  - `crontab:x::` and `Debian-exim:x::` mimic real mixed states.
  - `foo:*::` exists to mirror `group` entry.
- **Dependencies**:
  - Group names should match `group` one-to-one.
  - Consumed by shadow-utils code paths when updating/removing user references.
- **Integration role**:
  - Prevents test from operating on incomplete account databases.
  - Verifies `userdel` behavior in environments where `gshadow` is present.
- **Risks**:
  - Name drift from `group` can trigger errors unrelated to home-dir deletion logic.
  - Different lock markers (`*`, `x`) may affect code paths if test assumptions are strict.
- **Study notes**:
  - `gshadow` format: `group:passwd:admins:members`.
  - Empty admins/members fields are expected in this fixture.

### `sources/base-system/shadow/tests/usertools/09_userdel_del_homedir/config/etc/passwd`
- **Purpose**: User account fixture defining the target user for deletion.
- **Important symbols/config**:
  - Target: `foo:x:1000:1000::/home/foo:/bin/false`.
  - Home directory `/home/foo` is central to `del_homedir` scenario.
  - System users provide realistic baseline, reducing synthetic edge-case bias.
- **Dependencies**:
  - `foo` UID/GID must match `group` and `shadow`.
  - Home path likely corresponds to test filesystem fixture outside this file.
- **Integration role**:
  - Primary input for `userdel foo` execution and post-delete assertions.
  - Distinguishes account deletion from login-shell behavior (`/bin/false`).
- **Risks**:
  - If `/home/foo` does not exist in test setup, homedir deletion assertion may be weakened.
  - UID/GID collisions in fixture could mask intended behavior.
- **Study notes**:
  - `passwd` format: `name:passwd:UID:GID:GECOS:home:shell`.
  - Password placeholder `x` indicates actual auth data is in `shadow`.

### `sources/base-system/shadow/tests/usertools/09_userdel_del_homedir/config/etc/shadow`
- **Purpose**: Password-aging/auth fixture paired with `passwd`, including the deletable user `foo`.
- **Important symbols/config**:
  - `foo:!:12977:0:99999:7:::` and `Debian-exim:!:` indicate locked accounts.
  - Root has a hash; most system accounts use `*`.
  - Aging fields are populated consistently (`min=0`, `max=99999`, `warn=7`).
- **Dependencies**:
  - Must contain same usernames as `passwd` for correctness.
  - Parsed by shadow-utils during account removal/update.
- **Integration role**:
  - Ensures `userdel` test exercises real shadow-file update/removal behavior.
  - Supports assertions that `foo` is removed from auth databases, not just `passwd`.
- **Risks**:
  - Username mismatch with `passwd` can cause tool failure unrelated to homedir logic.
  - Field-count/format errors in `shadow` are high-impact for parser-based tests.
- **Study notes**:
  - `shadow` format: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `!` and `*` are both non-login states but may be handled differently in tooling.

