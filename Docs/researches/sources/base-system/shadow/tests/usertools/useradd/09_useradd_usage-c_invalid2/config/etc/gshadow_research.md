# Research: sources/base-system/shadow/tests/usertools/useradd/09_useradd_usage-c_invalid2/config/etc/gshadow

Source group: `group-007730-d32eefd486a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Fixture group database for the `useradd` test case `09_useradd_usage-c_invalid2`; provides a realistic pre-existing group namespace.
- **Important symbols/config**:
  - Standard `/etc/group` format: `name:passwd:GID:members`.
  - Mostly system groups (`root`, `daemon`, `sudo`, `shadow`, etc.), plus `users` (GID 100), `nogroup` (65534), `crontab` (101), `Debian-exim` (102).
  - Password field is uniformly `x` (group password stored in `gshadow`).
- **Dependencies**: Must stay aligned with `gshadow` (same group names) and with `passwd` primary GIDs used by accounts.
- **Integration role**: Baseline state used by `useradd` to validate/resolve group IDs and detect whether invalid `-c` usage leaves group files unchanged.
- **Risks**:
  - Distro-specific fixture (Debian-style groups) may hide portability issues.
  - Any mismatch with `gshadow` can cause false failures unrelated to `-c`.
- **Study notes**: Confirm the test asserts no unintended group creation/modification after invalid invocation.

### `config/etc/gshadow`
- **Purpose**: Secure group shadow counterpart for the same fixture set.
- **Important symbols/config**:
  - `/etc/gshadow` format: `name:passwd:admins:members`.
  - Most entries use `*` (no group password login); `crontab` and `Debian-exim` use `x`.
  - Empty admin/member lists throughout.
- **Dependencies**: Must be name-synchronized with `group`; tools in shadow suite may reject inconsistent pairs.
- **Integration role**: Ensures `useradd` runs in an environment where both group databases exist and are parseable.
- **Risks**:
  - Inconsistent password-field conventions (`*` vs `x`) could be intentional but may confuse expectations if tests compare exact content.
- **Study notes**: Check whether the harness snapshots and diffs this file after command failure paths.

### `config/etc/passwd`
- **Purpose**: Account database fixture representing a minimal Debian-like base system.
- **Important symbols/config**:
  - `/etc/passwd` format: `user:passwd:UID:GID:GECOS:home:shell`.
  - Includes root and common system/service users; no regular human users.
  - `Debian-exim` present with `/bin/false`; `nobody` uses UID/GID 65534.
  - Password field is `x` (actual credential in `shadow`).
- **Dependencies**:
  - Primary GIDs must exist in `group`.
  - Usernames must exist in `shadow`.
- **Integration role**: Starting identity state against which `useradd` behavior is tested (especially “invalid usage should not mutate passwd”).
- **Risks**:
  - Legacy/system-specific defaults (homes/shells) may differ across environments.
- **Study notes**: For this test family, key check is usually file immutability on usage error, not account provisioning logic.

### `config/etc/shadow`
- **Purpose**: Credential/aging fixture paired with `passwd` for the test sandbox.
- **Important symbols/config**:
  - `/etc/shadow` format: `user:hash:lastchg:min:max:warn:inactive:expire:flag`.
  - `root` has an MD5-style hash (`$1$...`); most system users are locked with `*`; `Debian-exim` uses `!`.
  - Aging fields mostly `12977/12991`, `min=0`, `max=99999`, `warn=7`.
- **Dependencies**:
  - Username parity with `passwd` is required.
  - Parsed by shadow utilities during account operations.
- **Integration role**: Ensures `useradd` exercises code paths with shadow enabled; supports verifying no shadow-side mutation on invalid `-c` usage.
- **Risks**:
  - Embedded hash is static test data; if leaked outside fixture context, weak historical hash format (MD5) is undesirable.
  - Timestamp constants are old and synthetic; should not be used for semantic aging tests unless explicitly intended.
- **Study notes**: Distinguish lock markers (`*` vs `!`) when interpreting expected auth semantics in related tests.

