# Research: sources/base-system/shadow/tests/passwd/18_passwd_root_change_password_user/config/etc/gshadow

Source group: `group-006888-e91c96866808`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/passwd/18_passwd_root_change_password_user/config/etc/group`
- **Purpose**: Group database fixture for test case `18_passwd_root_change_password_user`; provides deterministic GID/name mappings during `passwd` test execution.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `shadow`, `sudo`, etc.) with canonical low GIDs.
  - Test-specific principal: `foo:x:1000:` (primary user group for test user `foo`).
  - `x` in password field indicates shadowed group passwords (paired with `gshadow`).
- **Dependencies**: Consumed with matching `passwd`, `shadow`, and `gshadow` files; must stay UID/GID-consistent with `/etc/passwd`.
- **Integration role**: Ensures account/group resolution works while testing root-driven password change flow, avoiding failures from missing group metadata.
- **Risks/notes**:
  - Any UID/GID drift vs `/etc/passwd` breaks identity assumptions.
  - Missing `foo` group or changed GID `1000` would alter test semantics.

### `sources/base-system/shadow/tests/passwd/18_passwd_root_change_password_user/config/etc/gshadow`
- **Purpose**: Secure group-password/admin/member fixture complementing `/etc/group`.
- **Important symbols/config**:
  - One entry per group in `/etc/group`, including `foo`.
  - Most entries use `*` (group password disabled/locked in practice for this fixture style).
  - Empty admin/member lists (`::`) keep group privilege model minimal.
- **Dependencies**: Must stay entry-aligned with `/etc/group` names; shadow-utils parsers expect consistent group sets.
- **Integration role**: Prevents group-auth side effects from influencing the passwd test; keeps focus on user password change behavior.
- **Risks/notes**:
  - Inconsistent group presence/order can trigger parser or lookup errors in strict tooling.
  - Non-default tokens (e.g., `x` for some groups) are fixture-specific and should be preserved unless test intent changes.

### `sources/base-system/shadow/tests/passwd/18_passwd_root_change_password_user/config/etc/passwd`
- **Purpose**: User account fixture defining identities, UIDs/GIDs, homes, and login shells for the passwd test.
- **Important symbols/config**:
  - `root:x:0:0:...:/bin/bash` provides privileged actor.
  - Target user: `foo:x:1000:1000:::/bin/false` (non-login shell, test-local account).
  - Service/system accounts mostly non-interactive (`/bin/sh` or `/bin/false`) to reduce unrelated behavior.
- **Dependencies**:
  - Password hashes are externalized via `x` to `/etc/shadow`.
  - GID references must exist in `/etc/group` (notably `foo` -> GID `1000`).
- **Integration role**: Defines the principal set for invoking `passwd` as root and applying changes to `foo`.
- **Risks/notes**:
  - UID/GID mismatch with group fixture can invalidate test preconditions.
  - Shell/home differences can affect ancillary checks if test harness ever validates loginability.

### `sources/base-system/shadow/tests/passwd/18_passwd_root_change_password_user/config/etc/shadow`
- **Purpose**: Password-aging and hash fixture backing `/etc/passwd` for authentication/state transitions.
- **Important symbols/config**:
  - `root` and `foo` have explicit MD5-crypt hashes (`$1$...`) for deterministic starting credentials.
  - Many system accounts use `*` (locked/no password); `Debian-exim` uses `!` (explicitly disabled).
  - Aging fields (`lastchg`, `min=0`, `max=99999`, `warn=7`) standardized across entries.
- **Dependencies**: Must match usernames from `/etc/passwd`; `passwd` command mutates this file when root changes `foo`’s password.
- **Integration role**: Core state file the test likely asserts against (hash changed for `foo`, policy fields preserved/updated as expected).
- **Risks/notes**:
  - Hash algorithm `$1$` is legacy; fine for fixture determinism but not modern security.
  - Date counters (e.g., `12977`, `12991`) are static historical values; tests should avoid brittle assumptions beyond relative behavior.

