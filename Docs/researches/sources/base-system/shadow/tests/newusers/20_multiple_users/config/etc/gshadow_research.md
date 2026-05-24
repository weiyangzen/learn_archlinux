# Research: sources/base-system/shadow/tests/newusers/20_multiple_users/config/etc/gshadow

Source group: `group-006675-6de2767d4b04`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/20_multiple_users/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for the `newusers` `20_multiple_users` test, defining pre-existing groups and GIDs before test actions run.
- **Important symbols/config**: Standard system groups plus custom/high-edge entries like `foo:x:65535:foo`, `nogroup:x:65534:`, `users:x:100:`.
- **Dependencies**: Must stay consistent with usernames/GIDs in `passwd`; group names should align with `gshadow` entries for tools that enforce paired group databases.
- **Integration role**: Acts as input state for shadow-suite account/group mutation logic; test likely checks behavior when multiple users/groups exist and high numeric IDs are present.
- **Risks**: `foo` uses GID `65535` (boundary value on some systems), and `foo` is explicitly listed as a member of its own group; both can expose parser/validation edge cases.
- **Study notes**: Compare this file against `gshadow` for one-to-one group coverage; note that fixture intentionally includes Debian-style legacy/system groups.

### FILE: `sources/base-system/shadow/tests/newusers/20_multiple_users/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture for the same test scenario.
- **Important symbols/config**: Most entries use `*` in password field; `crontab` and `Debian-exim` use `x`; format is `group:passwd:admins:members`.
- **Dependencies**: Should correspond to `/etc/group` names for shadow-utils operations that read/write both files.
- **Integration role**: Provides authoritative group password/admin/member metadata during test execution.
- **Risks**: Visible mismatch risk: `foo` exists in `/etc/group` but is not present here; this may be intentional for robustness testing, but can trigger strict-consistency failures in some code paths.
- **Study notes**: The file has empty admin/member lists throughout, so test focus is likely existence/format handling rather than membership management.

### FILE: `sources/base-system/shadow/tests/newusers/20_multiple_users/config/etc/passwd`
- **Purpose**: Baseline `/etc/passwd` account database fixture for multi-user test setup.
- **Important symbols/config**: Includes system accounts and custom user `foo:x:65535:65535:User Foo - Gecos Field::/bin/sh`; also `Debian-exim` with `/bin/false`.
- **Dependencies**: Primary group IDs must exist in `/etc/group`; usernames should match `/etc/shadow`.
- **Integration role**: Supplies canonical user identity, UID/GID mapping, shell/home/GECOS values for `newusers` processing.
- **Risks**: `foo` uses UID/GID `65535` and empty home field, both useful edge conditions but potentially platform-sensitive.
- **Study notes**: Fixture combines daemon/service users with human-style metadata (`GECOS`) to exercise mixed parsing paths.

### FILE: `sources/base-system/shadow/tests/newusers/20_multiple_users/config/etc/shadow`
- **Purpose**: Secure password/aging fixture corresponding to `passwd` accounts.
- **Important symbols/config**: Mix of password states: empty (`root::...`), locked (`*`), disabled (`Debian-exim:!`), and hashed password for `foo` (`eKzSSVkXDoVUM`); aging fields set (e.g., `0:99999:7`).
- **Dependencies**: Username set should align with `/etc/passwd`; aging/password semantics depend on shadow-utils parser/auth rules.
- **Integration role**: Enables test coverage of account creation/update logic under varied password states and expiry metadata.
- **Risks**: Different lock/password markers (`*`, `!`, empty, hash) can trigger divergent behavior across tools; malformed synchronization with `passwd` would break account operations.
- **Study notes**: `foo` is the only clearly active hashed-password user in this fixture, making it the likely assertion target for password-path behavior.

