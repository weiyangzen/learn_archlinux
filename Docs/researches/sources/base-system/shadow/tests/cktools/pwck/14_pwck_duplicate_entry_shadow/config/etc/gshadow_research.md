# Research: sources/base-system/shadow/tests/cktools/pwck/14_pwck_duplicate_entry_shadow/config/etc/gshadow

Source group: `group-004976-1256e0b5035e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Test fixture for Unix group database used by `pwck` test case `14_pwck_duplicate_entry_shadow`.
- **Important symbols/config**:
  - Standard `/etc/group` format: `name:password:GID:members`.
  - Includes many system groups plus `foo:x:1000:` matching user `foo`’s primary GID.
  - `x` placeholders indicate shadowed group passwords.
- **Dependencies**:
  - Must align with `gshadow` group names.
  - GIDs referenced by `passwd` users (notably `foo` with GID `1000`).
- **Integration role**:
  - Provides a mostly valid baseline so the test can isolate a shadow-file defect rather than group-file defects.
- **Risks**:
  - Any accidental group mismatch with `gshadow` could introduce extra failures and mask the intended duplicate-shadow test signal.
- **Study notes**:
  - Presence of `foo` in both group and gshadow suggests this fixture intentionally keeps group databases consistent.

### `config/etc/gshadow`
- **Purpose**: Companion fixture for secure group database.
- **Important symbols/config**:
  - `/etc/gshadow` format: `group:passwd:admins:members`.
  - Most entries use `*` (locked/no usable group password); `crontab` and `Debian-exim` use `x`.
  - Contains `foo:*::` entry matching `/etc/group`.
- **Dependencies**:
  - Should track `/etc/group` entries one-to-one by group name.
- **Integration role**:
  - Supports account/group consistency checks while not being the intended failure source.
- **Risks**:
  - Divergence from `/etc/group` could trigger additional diagnostics unrelated to duplicate user entries in `/etc/shadow`.
- **Study notes**:
  - Empty admin/member fields keep fixture simple and focused.

### `config/etc/passwd`
- **Purpose**: User account fixture for `pwck` cross-checking with `/etc/shadow`.
- **Important symbols/config**:
  - `/etc/passwd` format: `user:passwd:UID:GID:gecos:home:shell`.
  - Contains users including `foo:x:1000:1000::/home:/bin/sh`.
  - `x` indicates shadow password storage.
- **Dependencies**:
  - Every passwd user should typically have one corresponding shadow entry.
  - GIDs should exist in `/etc/group` (e.g., `1000` via `foo` group).
- **Integration role**:
  - Supplies the canonical list of login names used to validate shadow uniqueness.
- **Risks**:
  - If passwd content changes (add/remove users), duplicate-shadow behavior under test may no longer be isolated or reproducible.
- **Study notes**:
  - Minimal user set reduces noise and makes duplicate `foo` in shadow easier to detect.

### `config/etc/shadow`
- **Purpose**: Primary fault-injection fixture; intentionally contains duplicate account entry.
- **Important symbols/config**:
  - `/etc/shadow` format: `user:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - `foo:!:` appears **twice** (duplicate login name), which is the core anomaly.
  - Password markers: hashed root password, `*` for system accounts, `!` for locked `foo`.
- **Dependencies**:
  - Must correspond to `/etc/passwd` usernames; uniqueness per username is expected in normal systems.
- **Integration role**:
  - Drives this test case’s expected `pwck` duplicate-entry detection path for shadow records.
- **Risks**:
  - If duplicate lines are removed/modified, test intent is lost.
  - Additional malformed fields could change which error path `pwck` reports first.
- **Study notes**:
  - This file is the intentional inconsistency; other fixture files are kept relatively coherent to isolate this specific validation rule.

