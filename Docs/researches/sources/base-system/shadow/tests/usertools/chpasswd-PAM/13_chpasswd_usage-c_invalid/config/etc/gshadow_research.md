# Research: sources/base-system/shadow/tests/usertools/chpasswd-PAM/13_chpasswd_usage-c_invalid/config/etc/gshadow

Source group: `group-007599-0f7c9bf25861`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/13_chpasswd_usage-c_invalid/config/etc/group`

- **Purpose**: Static `/etc/group` fixture for a `chpasswd` PAM test case (`usage-c_invalid`), providing baseline group database content.
- **Important symbols/config**:
  - Standard Debian-like system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, etc.).
  - Mostly empty member lists (final field empty), so membership is driven by primary GID in `/etc/passwd` unless explicitly added elsewhere.
  - Includes `crontab` (GID 101) and `Debian-exim` (GID 102), matching service-style accounts.
- **Dependencies**:
  - Must stay consistent with `/etc/gshadow` for group names/GIDs.
  - Indirectly relates to `/etc/passwd` primary group IDs.
- **Integration role**:
  - Used as part of the test environment snapshot; likely checked to ensure `chpasswd` behavior does not unintentionally alter group state.
- **Risks**:
  - Divergence from `gshadow` or `passwd` can create misleading test failures unrelated to the target option parsing.
- **Study notes**:
  - No explicit secondary group members means this file mainly validates parser/consistency, not membership mutation behavior.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/13_chpasswd_usage-c_invalid/config/etc/gshadow`

- **Purpose**: Companion secure group database fixture aligned to `group` for the same test case.
- **Important symbols/config**:
  - Most entries use `*` in password field (group password disabled/locked).
  - `crontab` and `Debian-exim` entries use `x` in password field, distinct from the common `*` pattern.
  - Admin/member lists are empty (`::`).
- **Dependencies**:
  - Name-level synchronization with `/etc/group` is required for coherent NSS/shadow-tool behavior.
- **Integration role**:
  - Provides complete group DB set so PAM/shadow utilities operate under realistic `/etc` layout.
- **Risks**:
  - Mixed `*` vs `x` semantics may matter for strict validators; accidental edits could change expected parser behavior.
- **Study notes**:
  - This file appears intended for completeness rather than exercising group-password logic directly.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/13_chpasswd_usage-c_invalid/config/etc/passwd`

- **Purpose**: Primary account database fixture for the `chpasswd` PAM invalid-usage test.
- **Important symbols/config**:
  - Includes standard system users plus `Debian-exim` and a test-looking local user `foo` (UID/GID 1000).
  - Shells are mostly non-login/system (`/bin/sh`, `/bin/false` for `Debian-exim`).
  - `foo` exists in `passwd` but has no corresponding entry in provided `shadow`.
- **Dependencies**:
  - UID/GID mapping depends on `/etc/group`.
  - Password aging/auth data should pair with `/etc/shadow`; missing `foo` entry is a notable cross-file condition.
- **Integration role**:
  - Defines account universe that `chpasswd` input resolution targets during test execution.
- **Risks**:
  - `passwd`/`shadow` mismatch (`foo`) can trigger failure modes that may confound option-validation assertions if not intentional.
- **Study notes**:
  - For this specific `usage-c_invalid` case, this mismatch may be deliberate to keep fixture realism high while focusing assertions on CLI/PAM option handling.

### `sources/base-system/shadow/tests/usertools/chpasswd-PAM/13_chpasswd_usage-c_invalid/config/etc/shadow`

- **Purpose**: Secure password database fixture paired with `passwd` for the same test scenario.
- **Important symbols/config**:
  - `root` has an actual hash (`$1$...`, MD5-crypt format), while most system accounts are `*` (locked).
  - `Debian-exim` uses `!` (disabled login).
  - Standard aging fields present (`lastchg:min:max:warn` pattern like `12977:0:99999:7`).
  - No `foo` entry despite `foo` existing in `passwd`.
- **Dependencies**:
  - Must align with `/etc/passwd` usernames for complete account coverage.
  - Used by PAM/shadow stack that `chpasswd` drives in this test suite.
- **Integration role**:
  - Baseline auth state to detect whether invalid `-c` usage causes changes or exits cleanly.
- **Risks**:
  - Real-looking root hash in test data is sensitive if copied outside isolated fixtures.
  - Missing `foo` may produce secondary errors depending on test input order/content.
- **Study notes**:
  - This fixture likely supports assertions around “usage error path should happen before credential mutation.”

