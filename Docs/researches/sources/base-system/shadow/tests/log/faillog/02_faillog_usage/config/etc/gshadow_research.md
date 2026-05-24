# Research: sources/base-system/shadow/tests/log/faillog/02_faillog_usage/config/etc/gshadow

Source group: `group-006311-06250d483dda`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/log/faillog/02_faillog_usage/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for the `faillog` usage test environment in `shadow` tests.
- **Important configuration**:
  - Canonical system groups with fixed GIDs (`root:0`, `daemon:1`, ..., `nogroup:65534`).
  - Includes service/test-relevant groups like `shadow:42`, `utmp:43`, `sudo:27`, `crontab:101`, `Debian-exim:102`.
- **Dependencies**:
  - Must stay consistent with `/etc/passwd` primary GIDs.
  - Paired with `/etc/gshadow` group security metadata.
- **Integration role**: Provides deterministic name↔GID resolution so `faillog`/NSS lookups behave predictably during test runs.
- **Risks**:
  - Any UID/GID mismatch versus `passwd` can cause lookup failures or misleading test behavior.
  - Debian-specific group set may reduce portability assumptions if reused outside this fixture.
- **Study notes**: This file is data-only; behavior impact comes from identity mapping completeness and consistency.

### `sources/base-system/shadow/tests/log/faillog/02_faillog_usage/config/etc/gshadow`
- **Purpose**: Secure group database fixture aligned with the test `/etc/group`.
- **Important configuration**:
  - Most entries use `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x`, indicating password data is expected elsewhere/placeholder semantics in traditional tooling.
  - No listed admins/members (`::`) for all groups.
- **Dependencies**:
  - Entry names must match `/etc/group`.
  - Parsed by shadow/group management utilities when secure group metadata is consulted.
- **Integration role**: Ensures group-security files exist and are parseable so tests exercise normal account database layout.
- **Risks**:
  - Divergence from `/etc/group` (missing/extra names) can trigger parser warnings or undefined utility behavior.
- **Study notes**: Minimalist by design; likely present to satisfy tool expectations rather than test group-password features.

### `sources/base-system/shadow/tests/log/faillog/02_faillog_usage/config/etc/passwd`
- **Purpose**: Test `/etc/passwd` fixture defining account identities for `faillog` usage scenarios.
- **Important configuration**:
  - System/service users with stable UIDs/GIDs (`root`, `daemon`, `www-data`, `Debian-exim`, etc.).
  - Includes `nobody` (`65534`) and non-login shells (`/bin/false` for `Debian-exim`) to represent realistic account types.
  - Password field is `x`, deferring hashes to `/etc/shadow`.
- **Dependencies**:
  - Requires matching username entries in `/etc/shadow`.
  - Primary GIDs must exist in `/etc/group`.
- **Integration role**: Supplies user list and UID ordering that `faillog` may enumerate/filter against.
- **Risks**:
  - Missing user in `shadow` or missing GID in `group` can cause lookup inconsistencies in tests.
- **Study notes**: This fixture intentionally resembles Debian baseline accounts to model realistic system state.

### `sources/base-system/shadow/tests/log/faillog/02_faillog_usage/config/etc/shadow`
- **Purpose**: Secure password-aging fixture backing the test `/etc/passwd`.
- **Important configuration**:
  - `root` has an actual hash (`$1$...` = MD5-crypt format), while most service users are locked with `*`; `Debian-exim` uses `!`.
  - Aging fields are set (`lastchg`, `min=0`, `max=99999`, `warn=7`) for parseable, consistent policy defaults.
- **Dependencies**:
  - One-to-one username alignment with `/etc/passwd`.
  - Consumed by shadow-aware utilities during account/security checks.
- **Integration role**: Completes a realistic account DB so `faillog` tests run in a full passwd/shadow context.
- **Risks**:
  - Weak/legacy hash algorithm for `root` (MD5-crypt) is insecure in production, though acceptable as deterministic test data.
  - Username drift from `passwd` will break account resolution paths.
- **Study notes**: Focus is fixture completeness, not authentication strength; lock markers (`*`/`!`) model non-login service accounts.

