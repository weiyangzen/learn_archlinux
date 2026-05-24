# Research: sources/base-system/shadow/tests/usertools/usermod/16_usermod_usage_-e_no_shadow_file/config/etc/gshadow

Source group: `group-008075-c58566a09c62`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/usermod/16_usermod_usage_-e_no_shadow_file/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `usermod` test case; defines group database state before command execution.
- **Important symbols/config**:
  - Standard group line format: `name:passwd:GID:members`.
  - Mostly system groups (`0..102`, `65534`) with empty membership lists.
  - `users:x:100:` present; no explicit per-user supplementary memberships listed.
- **Dependencies**:
  - Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
  - Consumed by shadow test harness/tools that emulate `/etc` files.
- **Integration role**:
  - Provides stable group namespace so test behavior focuses on `usermod -e` semantics, not group-resolution side effects.
- **Risks**:
  - If group names/GIDs drift from companion fixtures, failures may look like `usermod` bugs but are fixture-integrity issues.
  - Empty membership fields can hide bugs related to supplementary group updates (not exercised here).
- **Study notes**:
  - This file is intentionally “boring” and broad; it minimizes unrelated variability for a usage/error-path style test.

### `sources/base-system/shadow/tests/usertools/usermod/16_usermod_usage_-e_no_shadow_file/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture (`/etc/gshadow`) aligned to `group`.
- **Important symbols/config**:
  - Format: `group:passwd:admins:members`.
  - Most entries use `*` (locked/unusable group password); `crontab` and `Debian-exim` use `x`.
  - Admin/member fields are empty across entries.
- **Dependencies**:
  - Name-level parity with `/etc/group` is required.
  - Used by group-management paths even when the specific test target is user expiration.
- **Integration role**:
  - Keeps group-security metadata available so test isolation is about shadow-user file handling, not missing gshadow behavior.
- **Risks**:
  - Mismatch with `/etc/group` can trigger validation failures unrelated to `-e`.
  - Mixed `*` vs `x` password markers may encode distro-specific assumptions.
- **Study notes**:
  - Presence of a complete `gshadow` suggests the test scope is specifically “no user shadow file” rather than “no secure account DBs at all.”

### `sources/base-system/shadow/tests/usertools/usermod/16_usermod_usage_-e_no_shadow_file/config/etc/passwd`
- **Purpose**: Primary account database fixture with system users plus test user `foo`.
- **Important symbols/config**:
  - Format: `login:passwd:UID:GID:GECOS:home:shell`.
  - `foo:x:1000:1000::/nonexistent:/bin/sh` exists as the likely mutation target.
  - System/service users map to expected low UIDs; `nobody` at `65534`.
- **Dependencies**:
  - GIDs should resolve in `/etc/group`.
  - Shadow-enabled tools expect corresponding `/etc/shadow` entries for users (notably absent for `foo` here).
- **Integration role**:
  - Supplies identity records for `usermod` invocation and user lookup.
  - In a “no shadow file” scenario, this file may become the only account DB available to `usermod`.
- **Risks**:
  - `foo` lacking a shadow entry can affect error mode independently of file-missing conditions.
  - Nonexistent home/shell choices may influence unrelated code paths if test harness is not strict.
- **Study notes**:
  - `foo` is the key signal account to trace in assertions/logs for this test family.

### `sources/base-system/shadow/tests/usertools/usermod/16_usermod_usage_-e_no_shadow_file/config/etc/shadow`
- **Purpose**: Secure password/aging fixture; canonical place where `usermod -e` writes account expiration.
- **Important symbols/config**:
  - Format: `login:passwd:lastchg:min:max:warn:inactive:expire:flag`.
  - Contains many system users and `Debian-exim`, but **no `foo` entry**.
  - Expire/inactive fields are empty in shown records.
- **Dependencies**:
  - Must align with `/etc/passwd` usernames for complete shadow setups.
  - `usermod -e` behavior depends on availability/writability of this file.
- **Integration role**:
  - Central fixture for testing expiration-option handling; test name indicates this file may be removed/hidden by harness at runtime.
- **Risks**:
  - Apparent mismatch with test name (“no shadow file”) can confuse maintenance unless harness steps are documented nearby.
  - Missing `foo` here introduces a second failure axis (missing entry vs missing file).
- **Study notes**:
  - When validating this test, separate three cases: shadow file missing, shadow file present but user missing, and normal update path.

