# Research: sources/base-system/shadow/tests/usertools/usermod/36_usermod_move_homedir_existing_dir/config/etc/gshadow

Source group: `group-008155-98fc9a67f6fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `config/etc/group`
- **Purpose**: Group database fixture for `usermod` test `36_usermod_move_homedir_existing_dir`; defines baseline group memberships before home-directory move behavior is exercised.
- **Important symbols/config**:
  - `foo:x:1000:` creates a private group for user `foo` (GID 1000).
  - `users:x:100:foo` adds `foo` as a supplementary member of `users`.
  - Standard system groups (`root`, `daemon`, `sudo`, etc.) provide realistic distro-like context.
- **Dependencies**:
  - Must align with `passwd` (`foo` has primary GID 1000).
  - Should be mirrored in `gshadow` for group security metadata consistency.
- **Integration role**: Input to libc/NSS-style account/group lookup used by shadow tools during test execution.
- **Risks**:
  - If `foo` membership or GID mapping diverges from `passwd`/`gshadow`, test failures may be unrelated to homedir logic.
  - Realistic but noisy system groups can mask minimal reproduction details.
- **Study notes**: The key assertion-relevant part is that `foo` has both a primary group (`foo`, GID 1000) and at least one supplementary group (`users`).

### FILE: `config/etc/gshadow`
- **Purpose**: Secure group database fixture paired with `group`.
- **Important symbols/config**:
  - Most entries are `*` (no usable group password).
  - `crontab:x::` and `Debian-exim:x::` explicitly use `x` placeholder style.
  - `foo:*::` and `users:*::` match group names expected from `group`.
- **Dependencies**:
  - Name-level consistency with `group` is required.
  - Parsed by shadow suite utilities when updating group-related state.
- **Integration role**: Ensures group security metadata exists so `usermod` runs in a realistic environment, even if move-homedir path does not directly mutate group auth fields.
- **Risks**:
  - Missing/mismatched entries vs `group` can trigger validation/path errors that look like unrelated usermod regressions.
- **Study notes**: For this test, `gshadow` is mostly structural support; correctness is primarily cross-file consistency.

### FILE: `config/etc/passwd`
- **Purpose**: User account fixture; defines identity and home path that `usermod -d/-m` style operations act on.
- **Important symbols/config**:
  - `foo:x:1000:1000::/home/foo:/bin/false` is the focal account.
  - Primary group for `foo` is GID 1000, tying back to `group` entry `foo:x:1000:`.
  - Home directory `/home/foo` is the source path for move-homedir behavior.
- **Dependencies**:
  - Must match `shadow` for user presence/password state.
  - Must match `group` for primary GID resolution.
- **Integration role**: Primary input record that `usermod` edits (home directory field) during the test scenario.
- **Risks**:
  - Any fixture mismatch around `foo` UID/GID/home can invalidate what the test is actually measuring.
  - `/bin/false` shell implies non-login user; useful to avoid side effects, but not directly tied to homedir move semantics.
- **Study notes**: This file carries the core mutation target for the test.

### FILE: `config/etc/shadow`
- **Purpose**: Password-aging/auth fixture for users in `passwd`.
- **Important symbols/config**:
  - `foo:!:...` and `Debian-exim:!:...` are locked accounts.
  - System users mostly use `*` (disabled password auth).
  - Aging fields (`12977`, `99999`, `7`) provide stable, realistic defaults.
- **Dependencies**:
  - Usernames must correspond to `passwd`.
  - Shadow tooling may validate presence/format even when operation is not password-related.
- **Integration role**: Completes account database set so `usermod` runs against coherent passwd/shadow state.
- **Risks**:
  - If `foo` were missing here, some builds/configurations of tools may fail early and obscure homedir move behavior.
- **Study notes**: Not the direct mutation target for home move tests, but critical for fixture validity and tool acceptance.

