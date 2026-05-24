# Research: sources/base-system/shadow/tests/newusers/35_read_from_stdin/data/newusers.list

Source group: `group-006728-a1bd76db8932`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/35_read_from_stdin/data/group`

- **Purpose**: Seed `/etc/group` fixture for `newusers` test `35_read_from_stdin`; defines baseline groups before applying user creation from stdin.
- **Important symbols/config**: Standard `group` format `name:x:GID:members`. Includes system groups plus `foo1:x:1000:` and `foo2:x:1001:` matching test users.
- **Dependencies**: Must align with `passwd` GIDs and `gshadow` group names; parser behavior depends on valid colon-separated fields.
- **Integration role**: Acts as pre/post state reference to verify `newusers` does not break group database consistency while adding users.
- **Risks**: UID/GID coupling assumptions (1000/1001) are distro-style but not universal; malformed ordering or missing peer entries would create false failures.
- **Study notes**: Good example of minimal-membership groups (`members` empty) and system-account-heavy fixture design.

### FILE: `sources/base-system/shadow/tests/newusers/35_read_from_stdin/data/gshadow`

- **Purpose**: Companion `/etc/gshadow` fixture for group security metadata during same `newusers` stdin test.
- **Important symbols/config**: Format `group:passwd:admins:members`. Most entries use `*` (locked/no group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies**: Must contain same group names as `group`; toolchain expects synchronized `group`/`gshadow` sets.
- **Integration role**: Validates `newusers` flow preserves coherent group shadow data when user accounts are created.
- **Risks**: `*` vs `x` semantics can be implementation-sensitive; if test harness normalizes differently, assertions may become brittle.
- **Study notes**: Demonstrates that this case is user-focused, not group-password management; admins/members fields intentionally empty.

### FILE: `sources/base-system/shadow/tests/newusers/35_read_from_stdin/data/newusers.list`

- **Purpose**: Input payload consumed from stdin by `newusers`; defines accounts to create/update.
- **Important symbols/config**: Two lines in `newusers` format: `login:password:uid:gid:gecos:home:shell` (some fields empty for auto-allocation/default behavior).
- **Dependencies**: Drives expected additions in `passwd`/`shadow` (`foo1`, `foo2` with `/bin/sh` and gecos text).
- **Integration role**: Core trigger for the test objective “read entries from stdin” rather than file path input.
- **Risks**: Empty UID/GID/home fields rely on deterministic defaults in test harness; environment-specific defaults could affect portability.
- **Study notes**: Compact fixture isolates stdin parsing + account creation, avoiding unrelated options.

### FILE: `sources/base-system/shadow/tests/newusers/35_read_from_stdin/data/passwd`

- **Purpose**: `/etc/passwd` fixture representing expected account table including newly defined users.
- **Important symbols/config**: Standard fields `name:x:UID:GID:GECOS:home:shell`; `foo1` and `foo2` appear with UIDs/GIDs `1000/1001`, empty home, `/bin/sh`.
- **Dependencies**: Must match `group` GIDs and `shadow` account names; reflects results implied by `newusers.list`.
- **Integration role**: Primary verification artifact for account metadata after `newusers` stdin processing.
- **Risks**: Empty home directory fields for `foo1/foo2` are unusual in real systems; test logic must intentionally permit this.
- **Study notes**: Includes realistic Debian-like system accounts, helping catch accidental broad regressions in passwd writing logic.

### FILE: `sources/base-system/shadow/tests/newusers/35_read_from_stdin/data/shadow`

- **Purpose**: `/etc/shadow` fixture for password-aging/auth data expected after processing stdin user list.
- **Important symbols/config**: `foo1`/`foo2` password fields use templates `@PASS_DES ...@`; last-change uses `@TODAY@` token for dynamic date substitution by test harness.
- **Dependencies**: Requires hash-generation macro support and date-token expansion in test framework; names must match `passwd`.
- **Integration role**: Verifies that `newusers` sets encrypted passwords and aging metadata correctly when input provides cleartext passwords.
- **Risks**: Crypto backend or hash algorithm differences can change expected hashes; date token handling is time-sensitive if harness substitution fails.
- **Study notes**: The placeholder strategy makes test deterministic across runs while still asserting password-processing behavior.

