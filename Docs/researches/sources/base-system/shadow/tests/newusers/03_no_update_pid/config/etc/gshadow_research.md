# Research: sources/base-system/shadow/tests/newusers/03_no_update_pid/config/etc/gshadow

Source group: `group-006607-54bad322a6ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/03_no_update_pid/config/etc/group`
- **Purpose**: Test fixture for group database state in `newusers` scenario `03_no_update_pid`.
- **Important configuration**:
  - Standard system groups (`root`, `daemon`, `sudo`, etc.) with fixed low GIDs.
  - Custom/edge entry: `foo:x:65535:foo` (max 16-bit-style GID and explicit member list).
  - Includes `nogroup` at `65534`, plus service groups like `Debian-exim` (`102`) and `crontab` (`101`).
- **Dependencies**:
  - Must align with `/etc/gshadow` for group metadata and `/etc/passwd` primary GIDs.
- **Integration role**:
  - Provides baseline group map used by `newusers` when resolving existing groups and membership behavior.
- **Risks / notable quirks**:
  - `foo` exists here but not in provided `gshadow` (intentional inconsistency possible).
  - High-ID boundary values (`65534`, `65535`) stress parser/validation paths.
- **Study notes**:
  - Verify whether test expects `gshadow` backfill or strict no-touch behavior for mismatched group sets.

### `sources/base-system/shadow/tests/newusers/03_no_update_pid/config/etc/gshadow`
- **Purpose**: Secure group database fixture paired with `/etc/group`.
- **Important configuration**:
  - Most entries use `*` (disabled/locked group password).
  - `crontab` and `Debian-exim` use `x` in password field.
  - No `foo` entry despite `foo` in `/etc/group`.
- **Dependencies**:
  - Semantic pair with `/etc/group`; parsers often expect synchronized group names/order.
- **Integration role**:
  - Lets test exercise `newusers` behavior when secure group state differs from plain group file.
- **Risks / notable quirks**:
  - Missing `foo` may trigger repair/update logic in some tools; useful for “no update” assertions.
  - Mixed `*` vs `x` marker use may affect code paths that treat placeholders differently.
- **Study notes**:
  - Check whether test asserts no regeneration of absent `gshadow` entries.

### `sources/base-system/shadow/tests/newusers/03_no_update_pid/config/etc/passwd`
- **Purpose**: User account database fixture for the scenario.
- **Important configuration**:
  - Standard system users plus `Debian-exim` and custom user `foo`.
  - Edge user: `foo:x:65535:65535:User Foo - Gecos Field::/bin/sh` (max UID/GID, empty home field).
  - `nobody` at `65534:65534`; `Debian-exim` shell `/bin/false`.
- **Dependencies**:
  - Primary GIDs must exist in `/etc/group`.
  - Password placeholders correspond to `/etc/shadow`.
- **Integration role**:
  - Baseline identity map for `newusers` merge/update logic.
- **Risks / notable quirks**:
  - Boundary IDs (`65535`) may expose integer/sign handling issues.
  - Empty home directory field for `foo` can test empty-token parsing.
- **Study notes**:
  - Cross-check how `newusers` treats existing users at max UID/GID and sparse fields.

### `sources/base-system/shadow/tests/newusers/03_no_update_pid/config/etc/shadow`
- **Purpose**: Secure password/aging fixture corresponding to `/etc/passwd`.
- **Important configuration**:
  - `root` has empty password field (`root::...`).
  - Most system accounts locked via `*`; `Debian-exim` locked via `!`.
  - `foo` has a concrete hash `eKzSSVkXDoVUM` and aging fields set.
- **Dependencies**:
  - Username set should align with `/etc/passwd` (it does, including `foo`).
- **Integration role**:
  - Provides authoritative password/aging state to detect unintended writes by `newusers`.
- **Risks / notable quirks**:
  - Different lock markers (`*` vs `!`) may traverse different account-state logic.
  - Empty root password field is security-sensitive and parser-sensitive.
- **Study notes**:
  - Validate whether test checks for preservation of hash/aging metadata, especially for `foo` and lock markers.

