# Research: sources/base-system/shadow/tests/usertools/useradd/69_useradd_default_GROUPS_name/config/etc/gshadow

Source group: `group-007970-00db80eaa530`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/69_useradd_default_GROUPS_name/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for a `useradd` test case (`default_GROUPS_name`), providing a known group namespace.
- **Important symbols/config**:
  - Canonical system groups (`root`, `daemon`, `adm`, `sudo`, `users`, `nogroup`, etc.).
  - Fixed GIDs (notably `users:100`, `nogroup:65534`, `crontab:101`, `Debian-exim:102`).
  - Empty member lists for all groups, so test behavior is not influenced by preexisting memberships.
- **Dependencies**:
  - Must stay consistent with [`.../etc/gshadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/69_useradd_default_GROUPS_name/config/etc/gshadow).
  - Referenced by `useradd`/NSS parsing logic during test execution.
- **Integration role**: Baseline group database against which `useradd` resolves group names configured as defaults.
- **Risks**:
  - Name/GID drift vs companion files can create false failures.
  - Distro-flavored group set may hide portability issues if code assumes this exact inventory.
- **Study notes**: For this test, pay attention to name-based group resolution (not numeric-only paths) and post-create membership updates.

### `sources/base-system/shadow/tests/usertools/useradd/69_useradd_default_GROUPS_name/config/etc/gshadow`
- **Purpose**: Shadow-group counterpart fixture for group security/admin fields.
- **Important symbols/config**:
  - One entry per group from `/etc/group`.
  - Password/admin/member fields are empty or locked placeholders (`*`, `x`), minimizing auth-side variability.
- **Dependencies**:
  - Must remain line-for-line name-aligned with [`.../etc/group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/69_useradd_default_GROUPS_name/config/etc/group).
  - Consumed by shadow-utils group-management code paths.
- **Integration role**: Ensures group metadata updates from test actions can be validated in both visible and shadow group stores.
- **Risks**:
  - Missing/misaligned entries can break `useradd`/`gpasswd` behavior in ways unrelated to target logic.
  - Placeholder semantics (`*` vs `x`) may differ across environments/tools.
- **Study notes**: When analyzing failures, compare mutations in both `group` and `gshadow`; many tests implicitly require dual-file coherence.

### `sources/base-system/shadow/tests/usertools/useradd/69_useradd_default_GROUPS_name/config/etc/passwd`
- **Purpose**: Base `/etc/passwd` fixture with only system/service accounts.
- **Important symbols/config**:
  - No normal interactive user besides `root`; mostly service identities.
  - UID/GID mapping includes `nobody:65534` and service accounts like `Debian-exim:102`.
  - Shells mostly `/bin/sh`; non-login service shell (`/bin/false`) for `Debian-exim`.
- **Dependencies**:
  - Account names/GIDs should match entries in [`.../etc/group`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/69_useradd_default_GROUPS_name/config/etc/group).
  - Password state delegated to [`.../etc/shadow`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/69_useradd_default_GROUPS_name/config/etc/shadow).
- **Integration role**: Starting identity state before `useradd` creates a new account and applies default group policy.
- **Risks**:
  - Hardcoded IDs/home paths can mask bugs tied to nonstandard local policies.
  - Inconsistency with `shadow` can produce misleading auth/account test failures.
- **Study notes**: Verify whether the test expects only additive changes (new user) and no mutation of existing system accounts.

### `sources/base-system/shadow/tests/usertools/useradd/69_useradd_default_GROUPS_name/config/etc/shadow`
- **Purpose**: Password-aging/authentication fixture paired with `/etc/passwd`.
- **Important symbols/config**:
  - `root` has a concrete hash; most system users are locked with `*`.
  - `Debian-exim` is explicitly disabled with `!`.
  - Aging fields are mostly uniform (`min=0`, `max=99999`, `warn=7`).
- **Dependencies**:
  - Entry names must match [`.../etc/passwd`](/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/usertools/useradd/69_useradd_default_GROUPS_name/config/etc/passwd).
  - Read by shadow-utils when creating/updating users.
- **Integration role**: Stabilizes password-state behavior so the test can focus on `useradd` default-group name handling.
- **Risks**:
  - Real hash in fixtures is sensitive from a hygiene perspective (even if legacy/test-only).
  - Date/aging constants are static and can hide edge cases involving expiry logic.
- **Study notes**: For this work item, treat auth data as fixture scaffolding; primary signal is whether user creation path touches expected files/fields without desynchronization.

