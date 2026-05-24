# Research: sources/base-system/shadow/tests/usertools/useradd/61_useradd-K/config/etc/gshadow

Source group: `group-007938-b8609cc096a4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/61_useradd-K/config/etc/group`
- **Purpose**: Baseline `group` fixture for the `useradd` test case `61_useradd-K`; defines pre-existing groups and GIDs before test actions.
- **Important symbols/config**:
  - Canonical system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, etc.).
  - High-value numeric IDs: `0` (`root`), `100` (`users`), `65534` (`nogroup`).
  - Empty member lists for all groups, so membership effects from `useradd` are easy to detect.
- **Dependencies**:
  - Must stay consistent with `gshadow` group names.
  - GIDs should align with `passwd` primary group references where applicable.
- **Integration role**:
  - Input state for shadow-utils test harness; `useradd`/`group` logic reads this file to allocate/check groups.
- **Risks**:
  - Any UID/GID mismatch with `passwd` can create false test failures.
  - Distribution-specific group set may reduce portability if test expects exact names/IDs.
- **Study notes**:
  - Presence of Debian-flavored groups (`www-data`, `Debian-exim`) suggests Debian-like fixture assumptions.

### `sources/base-system/shadow/tests/usertools/useradd/61_useradd-K/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture for the same test scenario.
- **Important symbols/config**:
  - Format: `group:password:admins:members`.
  - Most entries use `*` (locked/no valid group password).
  - `crontab` and `Debian-exim` use `x`, indicating lookup via shadowed mechanism instead of direct lock marker.
- **Dependencies**:
  - Group names must match `etc/group` exactly.
  - Parsed by tools that enforce group password/admin semantics.
- **Integration role**:
  - Ensures group-security metadata exists during `useradd` operations so tests run against realistic dual-file group state.
- **Risks**:
  - Divergence from `group` can break group management commands or produce non-deterministic test behavior.
  - Mixed `*`/`x` conventions may hide assumptions in parser behavior.
- **Study notes**:
  - Empty admin/member fields across entries keep fixture focused on creation/default behavior, not delegation.

### `sources/base-system/shadow/tests/usertools/useradd/61_useradd-K/config/etc/passwd`
- **Purpose**: Baseline account database fixture used before invoking `useradd` in test `61_useradd-K`.
- **Important symbols/config**:
  - Standard 7-field passwd records with service/system users only (no regular human account besides `root`).
  - Shell diversity (`/bin/sh`, `/bin/bash`, `/bin/false`, `/bin/sync`) provides realistic account types.
  - Primary GIDs reference IDs declared in `group` (e.g., `www-data:33`, `Debian-exim:102`).
- **Dependencies**:
  - UID/GID coherence with `group`.
  - Name alignment with `shadow` for password-aging/auth fields.
- **Integration role**:
  - Starting identity namespace for UID/GID allocation and collision checks in `useradd`.
- **Risks**:
  - Hard-coded IDs can conflict with host assumptions if test harness accidentally reads host files.
  - Missing corresponding group entries for primary GIDs would invalidate test setup.
- **Study notes**:
  - `nobody` (`65534`) and service accounts imply this fixture is tuned for system-account edge behavior, not interactive users.

### `sources/base-system/shadow/tests/usertools/useradd/61_useradd-K/config/etc/shadow`
- **Purpose**: Secure password/aging fixture paired with `passwd` for authentication-policy defaults during test execution.
- **Important symbols/config**:
  - Field pattern includes `lastchg:min:max:warn`.
  - Most service users have `*` (disabled login password).
  - `Debian-exim:!` explicitly locked; `root` has an MD5-crypt hash (`$1$...`), indicating legacy hash format in fixture.
  - Aging defaults mostly `0:99999:7`.
- **Dependencies**:
  - Usernames must match `passwd` one-to-one.
  - Consumed by `useradd` logic when creating shadow entries and applying defaults (likely relevant to `-K` override tests).
- **Integration role**:
  - Provides deterministic baseline for password aging and lock-state assertions after account creation.
- **Risks**:
  - Legacy hash format could become incompatible with stricter modern policy defaults.
  - Date counters (`12977`, `12991`) are static and synthetic; tests relying on “current date” logic can become brittle.
- **Study notes**:
  - Fixture emphasizes locked/system accounts, which helps isolate `useradd` config/aging behavior from real authentication flows.

