# Research: sources/base-system/shadow/tests/chage/02/data/gshadow

Source group: `group-004553-211434d3fed3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chage/02/data/group`
- **Purpose**: Test fixture for `/etc/group` in `shadow`’s `chage` test case `02`; provides deterministic group-name/GID mapping.
- **Important symbols/config**: Standard system groups plus custom `myuser:x:424242:`. Format is `name:passwd:GID:members`.
- **Dependencies**: Consumed with matching `passwd`/`shadow` fixtures by libc/NSS-style account resolution during test execution.
- **Integration role**: Supplies primary group IDs used by users in `passwd` (notably `myuser` uses GID `424242` there).
- **Risks**: Empty member lists everywhere can hide supplementary-group behaviors. Any GID drift vs `passwd` would break assumptions.
- **Study notes**: Includes Debian-like baseline groups and `nogroup:65534`; useful for validating behavior against realistic distro layouts.

### `sources/base-system/shadow/tests/chage/02/data/gshadow`
- **Purpose**: Companion fixture for `/etc/gshadow`, enabling shadow-group metadata presence in tests.
- **Important symbols/config**: Most entries are `*` (no valid group password), while `crontab`, `Debian-exim`, `myuser` use `x`; no admins/members set.
- **Dependencies**: Must stay name-aligned with `group`; parsers/tools that inspect secure group data depend on this.
- **Integration role**: Completes the group database set so test environment resembles real shadow-enabled systems.
- **Risks**: `group`/`gshadow` entry mismatch would cause tool warnings/failures in stricter checks.
- **Study notes**: Sparse fields intentionally reduce variables; test likely does not target group-admin/member semantics.

### `sources/base-system/shadow/tests/chage/02/data/passwd`
- **Purpose**: Fixture for `/etc/passwd` user identities used by `chage` tests.
- **Important symbols/config**: `myuser:x:424248:424242::/home:/bin/bash` links custom UID to group GID `424242`. Service accounts mostly `/bin/sh`; `Debian-exim` uses `/bin/false`.
- **Dependencies**: Cross-references `shadow` by username for aging/password data; cross-references `group` by primary GID.
- **Integration role**: Provides account metadata (`uid/gid/home/shell`) while `shadow` provides password-aging fields `chage` manipulates/reports.
- **Risks**: No `myuser` gecos/home detail beyond `/home`; if tests assume valid home paths, behavior may vary. `nobody` user exists while group fixture uses `nogroup` naming convention.
- **Study notes**: Realistic mixed account set (root/system/service/user) helps cover non-interactive and interactive user cases.

### `sources/base-system/shadow/tests/chage/02/data/shadow`
- **Purpose**: Fixture for `/etc/shadow` containing password hashes and aging policy data for `chage`.
- **Important symbols/config**: Aging fields mostly `12977:0:99999:7:::`; `root` and `myuser` have hash values; many service users have `*`; `Debian-exim` is locked with `!`.
- **Dependencies**: Must align usernames with `passwd`; `chage` reads/writes these aging columns.
- **Integration role**: Core data source for password last-change date, min/max days, warning period, and lock state assertions in test `02`.
- **Risks**: Hash prefix `$1$` indicates MD5-crypt (legacy/weak by modern standards), acceptable for fixtures but not production-like security posture.
- **Study notes**: Uniform policy values simplify expected-output assertions; differences (`*` vs `!` vs real hash) allow lock-state path coverage.

