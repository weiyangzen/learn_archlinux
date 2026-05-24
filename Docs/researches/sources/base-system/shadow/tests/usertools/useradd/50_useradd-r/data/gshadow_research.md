# Research: sources/base-system/shadow/tests/usertools/useradd/50_useradd-r/data/gshadow

Source group: `group-007896-35fccc01e634`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/useradd/50_useradd-r/data/group`
- **Purpose**: Test fixture for `/etc/group` state before/after `useradd -r` behavior is validated.
- **Important symbols/config**:
  - Format: `group_name:passwd:GID:members`.
  - Includes standard system groups (`root`, `daemon`, etc.) plus test group `foo:x:999:`.
  - `users` at GID `100`, `nogroup` at `65534`, and `foo` at high-but-not-reserved `999`.
- **Dependencies**:
  - Must align with `passwd` primary GIDs and with `gshadow` group names.
- **Integration role**:
  - Provides baseline group namespace so test can detect whether `useradd -r` picks/avoids certain GID ranges or collides with existing IDs.
- **Risks / edge cases**:
  - `foo` at GID `999` is near common system-user ranges; assumptions about “system” ranges differ by distro/config.
  - Empty member lists mean supplementary-group behavior is not exercised here.
- **Study notes**:
  - Cross-check `foo` here with `passwd` user `foo` (GID `999`) and `gshadow` entry `foo:!::`.

### `sources/base-system/shadow/tests/usertools/useradd/50_useradd-r/data/gshadow`
- **Purpose**: Companion fixture for `/etc/gshadow` consistency checks during `useradd -r` tests.
- **Important symbols/config**:
  - Format: `group_name:passwd:admins:members`.
  - Most groups use `*` (no valid group password), `crontab`/`Debian-exim` use `x`, `foo` uses `!`.
- **Dependencies**:
  - Group names must match `group`; otherwise group database integrity checks fail.
- **Integration role**:
  - Ensures test covers behavior when secure group metadata exists, including mixed lock markers (`*`, `x`, `!`).
- **Risks / edge cases**:
  - Different lock markers may be interpreted differently by tools; test may implicitly depend on shadow semantics.
  - Empty admins/members fields keep scope narrow (no admin/member mutation scenarios).
- **Study notes**:
  - `foo:!::` suggests explicitly locked group credential state for the test subject group.

### `sources/base-system/shadow/tests/usertools/useradd/50_useradd-r/data/passwd`
- **Purpose**: Fixture for `/etc/passwd` representing baseline accounts for `useradd -r` test setup.
- **Important symbols/config**:
  - Format: `user:passwd:UID:GID:GECOS:home:shell`.
  - Includes many system users plus `foo:x:101:999::/tmp/foo:/bin/foobar`.
  - `foo` uses UID `101` and primary GID `999`, with nonstandard shell `/bin/foobar`.
- **Dependencies**:
  - UID/GID values must match `group` and `shadow` (`foo` present in both).
- **Integration role**:
  - Creates realistic preexisting account landscape so tests can validate ID allocation/conflict logic for system-user creation.
- **Risks / edge cases**:
  - `/bin/foobar` likely nonexistent; fine for parsing tests but can break execution paths that validate shell existence.
  - Mixed shells (`/bin/sh`, `/bin/false`, `/bin/sync`) may affect tests that invoke login-shell checks.
- **Study notes**:
  - `foo` appears as a deliberate boundary case: low-ish UID with high system-ish GID and atypical shell/home.

### `sources/base-system/shadow/tests/usertools/useradd/50_useradd-r/data/shadow`
- **Purpose**: `/etc/shadow` fixture for password-aging/lock-state context during `useradd -r` tests.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:flag`.
  - Most service users use `*`; `Debian-exim` and `foo` use `!` (locked).
  - `foo` line: `foo:!:@TODAY@::::::` uses placeholder token.
- **Dependencies**:
  - Must align by username with `passwd`.
  - `@TODAY@` implies preprocessing/substitution step by test harness.
- **Integration role**:
  - Verifies generated/updated shadow entries, especially date handling for newly created system users.
- **Risks / edge cases**:
  - If `@TODAY@` replacement fails, tests may become nondeterministic or fail parse/compare.
  - Hash/lock-marker semantics (`*` vs `!`) can alter expected account lock behavior.
- **Study notes**:
  - `@TODAY@` is the key dynamic field; likely the main assertion hook for creation date correctness.

