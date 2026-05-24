# Research: sources/base-system/shadow/tests/usertools/03/config/etc/gshadow

Source group: `group-007319-3b52c3f0f57e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/usertools/03/config/etc/group`

- **Purpose**: Static `/etc/group` fixture for `shadow` usertools test case `03`; defines canonical group names, GIDs, and membership lists.
- **Important symbols/configuration**:
  - Format: `group_name:passwd_field:gid:members`.
  - Includes standard system groups (`root`, `daemon`, `sudo`, `audio`, etc.), service groups (`www-data`, `Debian-exim`), and custom high-ID group `myuser:x:424242:`.
  - `nogroup` uses `65534`, matching common “nobody/nogroup” conventions.
- **Dependencies**:
  - Must align with `passwd` primary GIDs and `gshadow` group names.
  - Consumed by libc/NSS and shadow tooling in test harness.
- **Integration role**:
  - Provides group database baseline for user/group lookup and mutation behavior under test.
- **Risks**:
  - Group-name or GID mismatch versus `passwd`/`gshadow` can produce false test failures.
  - Sparse member lists may hide supplementary-group edge cases unless other fixtures cover them.
- **Study notes**:
  - `myuser` is intentionally non-system range (`424242`) to validate handling of large local IDs.

## FILE: `sources/base-system/shadow/tests/usertools/03/config/etc/gshadow`

- **Purpose**: Shadowed group database fixture paired with `group`, used for group password/admin/member metadata.
- **Important symbols/configuration**:
  - Format: `group_name:passwd:admins:members`.
  - Most entries use `*` (locked/no usable group password).
  - `crontab`, `Debian-exim`, `myuser` use `x` placeholder.
- **Dependencies**:
  - Group names must one-to-one match `/etc/group`.
  - Parsed by shadow group-management tools that expect consistency across both files.
- **Integration role**:
  - Enables tests that verify secure group metadata handling separate from public `group`.
- **Risks**:
  - Inconsistent lock markers (`*` vs `x`) may affect behavior depending on tool semantics being tested.
  - Missing entries for any `group` line can break strict parsers.
- **Study notes**:
  - Empty admin/member fields across all groups indicate this fixture focuses on baseline parsing, not delegated group administration.

## FILE: `sources/base-system/shadow/tests/usertools/03/config/etc/passwd`

- **Purpose**: `/etc/passwd` fixture defining users, UIDs/GIDs, homes, and shells for test case `03`.
- **Important symbols/configuration**:
  - Format: `user:passwd_placeholder:uid:gid:gecos:home:shell`.
  - Includes standard system/service accounts, plus:
    - `myuser:x:424242:424242::/home:/bin/bash`
    - `testsuite::424243:424243::/home:/bin/bash` (empty password field in passwd DB)
  - `Debian-exim` uses `/bin/false` shell (non-login service account pattern).
- **Dependencies**:
  - UIDs/GIDs should match `group` and `shadow` coverage where applicable.
  - `testsuite` has no corresponding `shadow` entry in provided fixture, likely intentional for a specific edge path.
- **Integration role**:
  - Drives account lookup and account-state transitions under test (including atypical entries).
- **Risks**:
  - Shared home `/home` for multiple users can mask per-user home assumptions.
  - Absence of a `shadow` line for `testsuite` may trigger tool-specific fallback/error behavior.
- **Study notes**:
  - Empty passwd field for `testsuite` is a key anomaly worth tracing in test assertions.

## FILE: `sources/base-system/shadow/tests/usertools/03/config/etc/shadow`

- **Purpose**: `/etc/shadow` fixture with password hashes/locks and aging policy metadata.
- **Important symbols/configuration**:
  - Format: `user:hash_or_lock:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` and `myuser` contain MD5-crypt style hashes (`$1$...`), enabling positive-auth test paths.
  - Most system users use `*` (locked/non-authenticating).
  - `Debian-exim:!` explicitly locked.
  - Aging values mostly `0:99999:7` with `lastchg` around `12977/12991`.
- **Dependencies**:
  - Username set should correspond to `passwd` for normal account management flow.
  - Parsed by PAM/shadow utilities alongside passwd database.
- **Integration role**:
  - Supplies credential/aging state needed to test password checks, lock handling, and expiry logic.
- **Risks**:
  - Legacy MD5 hash format is weak by modern standards; acceptable in fixtures but not production-like.
  - Missing `testsuite` entry (present in `passwd`) can expose divergent behavior across utilities.
- **Study notes**:
  - Distinct lock markers (`*` vs `!`) allow testing differences between “no login password” and “explicitly locked” semantics.

