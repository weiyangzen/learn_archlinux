# Research: sources/base-system/shadow/tests/newusers/35_read_from_stdin/config/etc/gshadow

Source group: `group-006726-42306c119f2a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/35_read_from_stdin/config/etc/group`
- **Purpose**: Fixture group database for `newusers` test case `35_read_from_stdin`; provides a realistic baseline of system groups before test input is applied.
- **Important symbols/config**: Standard `/etc/group` format `name:passwd:GID:members`. Includes many low-numbered system GIDs plus `users` (100), `crontab` (101), `Debian-exim` (102), and `nogroup` (65534).
- **Dependencies**: Must stay consistent with `passwd` primary GIDs and with `gshadow` group names.
- **Integration role**: Used by shadow test harness to validate account/group creation or updates when `newusers` reads from stdin.
- **Risks**: Any mismatch of group names/GIDs versus `passwd`/`gshadow` can cause test failures unrelated to stdin logic; distro-specific groups could make fixture portability fragile.
- **Study notes**: This fixture resembles Debian-style defaults and intentionally includes service/system groups to exercise non-trivial lookup paths.

### `sources/base-system/shadow/tests/newusers/35_read_from_stdin/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture aligned to the `group` file for the same test.
- **Important symbols/config**: `/etc/gshadow` format `name:passwd:admins:members`. Most entries use `*` (locked/no group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies**: Group names must map 1:1 with `group`; semantics depend on shadow tools parsing group password/admin/member fields.
- **Integration role**: Ensures `newusers` and related shadow utilities operate with both public and shadowed group metadata present.
- **Risks**: Divergence from `group` entries can trigger consistency checks; unusual `x` vs `*` patterns may affect behavior if code paths inspect password markers.
- **Study notes**: Empty admin/member lists keep focus on account creation behavior rather than supplementary membership manipulation.

### `sources/base-system/shadow/tests/newusers/35_read_from_stdin/config/etc/passwd`
- **Purpose**: Baseline account database fixture for stdin-driven `newusers` testing.
- **Important symbols/config**: `/etc/passwd` fields `name:x:UID:GID:GECOS:home:shell`. Includes root/system/service users and `nobody` (65534). `Debian-exim` has `/bin/false`, indicating non-login service account.
- **Dependencies**: Primary GIDs must exist in `group`; usernames must align with `shadow` entries.
- **Integration role**: Starting state for UID/GID collision checks, name existence checks, and account insertion/update semantics under test.
- **Risks**: If fixture users overlap unexpectedly with test input, failures may reflect fixture assumptions rather than parser behavior; shell/home conventions are distro-biased.
- **Study notes**: Many accounts are locked/non-interactive by shell choice, mirroring production-like system account patterns useful for regression realism.

### `sources/base-system/shadow/tests/newusers/35_read_from_stdin/config/etc/shadow`
- **Purpose**: Secure password-aging fixture paired with `passwd` for the same test scenario.
- **Important symbols/config**: `/etc/shadow` format `name:hash:lastchg:min:max:warn:inactive:expire:reserved`. Root has empty hash; most system users use `*`; `Debian-exim` uses `!` (locked). Aging values commonly `0:99999:7`.
- **Dependencies**: Usernames must match `passwd`; shadow parsing logic in `newusers`/libshadow relies on exact field count and separators.
- **Integration role**: Enables testing with realistic locked/system-password states while processing stdin-fed new user records.
- **Risks**: Empty root hash is sensitive from a security standpoint (acceptable in isolated fixture but dangerous if reused); inconsistent markers (`*`, `!`, empty) can change auth/lock semantics.
- **Study notes**: Mixed lock markers are useful for coverage of account state handling, not just happy-path credential creation.

