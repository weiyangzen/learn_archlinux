# Research: sources/base-system/shadow/tests/newusers/36_create_user_encrypted/config/etc/gshadow

Source group: `group-006730-63a40d0cb82a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newusers/36_create_user_encrypted/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for the `newusers` test case `36_create_user_encrypted`; defines pre-existing groups before test execution.
- **Important symbols/config**:
  - Standard group format: `name:passwd:GID:members`.
  - Mostly locked placeholder password field `x` (shadowed group passwords expected in `gshadow`).
  - Includes common system groups and Debian-specific entries (`crontab`, `Debian-exim`).
  - Notable IDs: `root(0)`, `users(100)`, `nogroup(65534)`.
- **Dependencies**:
  - Must align with `gshadow` entries by group name.
  - Referenced by account/group-management logic in Shadow tools (`newusers`, group resolution).
- **Integration role**:
  - Provides deterministic group namespace so test can verify only intended group/user changes.
- **Risks**:
  - Name/GID mismatch versus `gshadow` can cause auth DB inconsistency.
  - Duplicate or reordered entries could break brittle expected-output comparisons.
- **Study notes**:
  - Useful to compare against post-test fixture/output to identify whether `newusers` mutates group membership or only user records.

### `sources/base-system/shadow/tests/newusers/36_create_user_encrypted/config/etc/gshadow`
- **Purpose**: Baseline `/etc/gshadow` fixture paired with the group file for secure group metadata.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Most entries use `*` (no valid group password login); `crontab` and `Debian-exim` use `x`.
  - Empty admin/member lists across all groups in this baseline.
- **Dependencies**:
  - Must remain synchronized with `/etc/group` group names.
  - Consumed by Shadow suite group validation/parsing.
- **Integration role**:
  - Ensures tests run with a realistic secure-group backend, even if membership edits are not the primary focus.
- **Risks**:
  - Divergence from `group` fixture can trigger failures unrelated to encrypted-user creation path.
  - Semantics of `*` vs `x` may matter if test asserts exact lock-state behavior.
- **Study notes**:
  - Check whether this case expects any gshadow mutation; current fixture suggests “static baseline” intent.

### `sources/base-system/shadow/tests/newusers/36_create_user_encrypted/config/etc/passwd`
- **Purpose**: Baseline `/etc/passwd` fixture listing existing accounts prior to creating a new encrypted-password user.
- **Important symbols/config**:
  - Format: `user:x:UID:GID:GECOS:home:shell`.
  - Uses `x` placeholder, implying real password hashes are in `/etc/shadow`.
  - Includes only system/service users plus `root`; no normal interactive user besides root.
  - Presence of `nobody(65534)` and service account `Debian-exim(102)`.
- **Dependencies**:
  - UID/GID references depend on `/etc/group`.
  - Password state depends on `/etc/shadow`.
- **Integration role**:
  - Serves as precondition snapshot for `newusers` add-user logic and uniqueness checks (name/UID/GID conflicts).
- **Risks**:
  - Inconsistent UID/GID mappings vs group file can produce misleading test failures.
  - Shell/home defaults may affect tools that validate account properties beyond password encryption.
- **Study notes**:
  - For encrypted-user creation tests, key postcondition is typically new passwd entry + corresponding shadow hash insertion.

### `sources/base-system/shadow/tests/newusers/36_create_user_encrypted/config/etc/shadow`
- **Purpose**: Baseline `/etc/shadow` fixture containing account password/auth-aging state for encrypted-password creation testing.
- **Important symbols/config**:
  - Format: `user:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has empty password field (`root::...`), many system users are locked with `*`, `Debian-exim` locked with `!`.
  - Aging values mostly `12977`/`12991`, `min=0`, `max=99999`, `warn=7`.
- **Dependencies**:
  - Must align by username with `/etc/passwd`.
  - Parsed by Shadow’s password update/encryption path used by `newusers`.
- **Integration role**:
  - Critical control file for this specific test theme (“create user encrypted”): expected output likely asserts hash algorithm/prefix and shadow entry correctness.
- **Risks**:
  - Existing lock-state variants (`*` vs `!` vs empty) can affect edge-case behavior if test code assumes one lock convention.
  - Any username drift from `passwd` causes hard failures in account DB handling.
- **Study notes**:
  - When reviewing test outcomes, focus on new user’s shadow password token shape (e.g., hash prefix) and aging field defaults relative to this baseline.

