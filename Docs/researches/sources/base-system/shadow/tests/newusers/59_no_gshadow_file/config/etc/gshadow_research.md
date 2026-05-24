# Research: sources/base-system/shadow/tests/newusers/59_no_gshadow_file/config/etc/gshadow

Source group: `group-006820-3d1ec4c8fb7e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/59_no_gshadow_file/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for the `newusers` test case; defines canonical system groups and GIDs before test actions.
- **Important symbols/config**: `name:x:GID:members` format; `x` indicates group password stored in `/etc/gshadow` (or unused). Includes standard low-ID system groups (`root`, `daemon`, `shadow`) plus site/service groups (`crontab`, `Debian-exim`).
- **Dependencies**: Must stay consistent with `/etc/passwd` primary GIDs and `/etc/gshadow` group name set.
- **Integration role**: Input state for account/group management tooling under test (`newusers` path), especially group existence and ID mapping behavior.
- **Risks**: Any GID/name drift versus `passwd` can break expected resolution; membership fields are mostly empty, so tests relying on supplementary members must add them explicitly.
- **Study notes**: Verify one-to-one group-name coverage with `gshadow`; check special groups (`shadow`, `sudo`) because permission-related regressions often surface there first.

### `sources/base-system/shadow/tests/newusers/59_no_gshadow_file/config/etc/gshadow`
- **Purpose**: Secure group database fixture (`/etc/gshadow`) paired with `/etc/group`.
- **Important symbols/config**: `name:passwd:admins:members`; most entries use `*` (no valid group password). `crontab` and `Debian-exim` use `x` in password field, notable deviation to watch in parser/update behavior.
- **Dependencies**: Must track `/etc/group` group names exactly; tooling may require both files for coherent group updates.
- **Integration role**: Establishes expected secure-group metadata handling for the test scenario.
- **Risks**: Missing or inconsistent entries relative to `/etc/group` can trigger fallback/rebuild code paths; mixed `*` vs `x` tokens can expose edge cases.
- **Study notes**: Compare line-by-line against `group` for completeness; this test name suggests behavior around absent `gshadow`, so this file likely represents baseline material used before simulated removal.

### `sources/base-system/shadow/tests/newusers/59_no_gshadow_file/config/etc/passwd`
- **Purpose**: Baseline `/etc/passwd` account list for system and service users.
- **Important symbols/config**: `name:x:UID:GID:gecos:home:shell`; service accounts mostly `/bin/sh`, `Debian-exim` uses `/bin/false`; `nobody` uses `65534`.
- **Dependencies**: Primary GIDs must exist in `/etc/group`; corresponding shadow entries must exist in `/etc/shadow`.
- **Integration role**: Source-of-truth for user identity metadata that `newusers` may extend/modify during test execution.
- **Risks**: UID/GID mismatch with group/shadow fixtures can invalidate test assumptions; login shell/home choices can affect behavior in tests that invoke account policy checks.
- **Study notes**: Confirm every passwd user has a shadow row and valid primary group mapping; note Debian-like defaults (useful when comparing expected outputs).

### `sources/base-system/shadow/tests/newusers/59_no_gshadow_file/config/etc/shadow`
- **Purpose**: Baseline `/etc/shadow` credential-aging data aligned with passwd accounts.
- **Important symbols/config**: `name:passwd:lastchg:min:max:warn:inactive:expire:reserved`; many accounts are locked with `*`; `Debian-exim` uses `!`; `root` has an empty password field (`root::...`).
- **Dependencies**: Must contain same user set as `/etc/passwd`; password-state semantics interact with auth/account-management logic in shadow tools.
- **Integration role**: Provides controlled password/aging state for `newusers` test behavior validation.
- **Risks**: Empty root password field is highly sensitive in real systems (acceptable in isolated fixtures but dangerous if reused); differing lock markers (`*` vs `!`) can affect edge-case expectations.
- **Study notes**: Check parser expectations for lock-token variants and aging fields; verify date integers are treated as fixture constants, not real-time assertions.

