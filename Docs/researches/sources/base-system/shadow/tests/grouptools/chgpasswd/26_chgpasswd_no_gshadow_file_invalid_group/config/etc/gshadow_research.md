# Research: sources/base-system/shadow/tests/grouptools/chgpasswd/26_chgpasswd_no_gshadow_file_invalid_group/config/etc/gshadow

Source group: `group-005729-5f979017a9e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Baseline group database for the `chgpasswd` test fixture `26_chgpasswd_no_gshadow_file_invalid_group`.
- **Important symbols/config**:
  - Standard `/etc/group` format: `group_name:password_placeholder:GID:members`.
  - Mostly system groups with fixed low GIDs plus `users` (100), `nogroup` (65534), `crontab` (101), `Debian-exim` (102).
  - Group password field is uniformly `x`, indicating shadowed group passwords are expected.
- **Dependencies**:
  - Must stay consistent with `config/etc/gshadow` entries for group names.
  - Indirectly tied to `passwd`/`shadow` via user primary GIDs (e.g., `www-data`, `backup`, `Debian-exim`).
- **Integration role**:
  - Acts as authoritative group-name/GID source when `chgpasswd` resolves target groups.
  - Provides valid-group universe so the test can detect behavior for an invalid group input.
- **Risks**:
  - If group names diverge from `gshadow`, test behavior may shift from “invalid group handling” to consistency/parsing failures.
  - Editing GIDs may break fixture assumptions for user/group linkage.
- **Study notes**:
  - This file intentionally has no explicit member lists; test focus is likely on group existence and password update path, not membership mutation.

### `config/etc/gshadow`
- **Purpose**: Shadow group-password metadata companion to `group` for the same test fixture.
- **Important symbols/config**:
  - Format: `group_name:encrypted_or_locked_password:admins:members`.
  - Most groups use `*` (locked/no login via group password).
  - `crontab` and `Debian-exim` use `x` instead of `*`, which is notable and may exercise alternate parser/validation paths.
- **Dependencies**:
  - One-to-one name alignment expected with `config/etc/group`.
  - Consumed by `chgpasswd` when handling group password updates, unless test flow removes/ignores gshadow per case intent.
- **Integration role**:
  - Provides stored group password state for update/validation operations.
  - Serves as “present baseline” even though test case name suggests a no-gshadow scenario during execution.
- **Risks**:
  - Presence of this file in a “no gshadow file” test can be confusing; harness likely manipulates it at runtime.
  - Non-uniform password markers (`*` vs `x`) could cause false assumptions if test logic expects only one style.
- **Study notes**:
  - Verify in surrounding test scripts whether this file is deleted/renamed before `chgpasswd` invocation.

### `config/etc/passwd`
- **Purpose**: User account fixture backing group-related tests.
- **Important symbols/config**:
  - Standard `/etc/passwd` entries for system accounts.
  - Primary GIDs map to groups from `config/etc/group` (e.g., `man:...:12`, `www-data:...:33`, `Debian-exim:...:102`).
  - Shells are mostly non-interactive (`/bin/sh`, `/bin/false`), consistent with system test fixture data.
- **Dependencies**:
  - Depends on `group` for valid primary GID resolution.
  - Password hashes are delegated to `config/etc/shadow` via `x`.
- **Integration role**:
  - Ensures account/group namespace coherence so `chgpasswd` tests run in realistic NSS-like data conditions.
- **Risks**:
  - Missing users for referenced GIDs or mismatch with `group` can create unrelated failures.
  - If parser behavior changes around empty GECOS/home/shell fields, fixture may break unexpectedly.
- **Study notes**:
  - `nobody` uses UID/GID 65534, matching `nogroup`; useful sanity check for high-ID mapping.

### `config/etc/shadow`
- **Purpose**: Password aging/hash fixture for users corresponding to `passwd`.
- **Important symbols/config**:
  - Standard `/etc/shadow` format with aging fields.
  - `root` has an actual MD5-crypt-style hash (`$1$...`), many system users are locked (`*`), `Debian-exim` is disabled (`!`).
  - Aging defaults (`0:99999:7`) are consistent across entries.
- **Dependencies**:
  - Name alignment with `config/etc/passwd` is required.
  - Mostly orthogonal to group password updates, but required for a complete `/etc` account fixture.
- **Integration role**:
  - Stabilizes authentication/account parsing context while `chgpasswd` group-path logic is tested.
- **Risks**:
  - Hash-marker differences (`*` vs `!` vs real hash) may alter behavior if test utilities unexpectedly touch user auth state.
  - Stale fixture dates/aging values could affect tests that include date-sensitive checks.
- **Study notes**:
  - For this specific grouptools case, shadow is likely environmental scaffolding rather than direct assertion target.

