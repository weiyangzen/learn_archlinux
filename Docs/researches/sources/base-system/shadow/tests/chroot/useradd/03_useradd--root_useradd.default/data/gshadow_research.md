# Research: sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/data/gshadow

Source group: `group-004759-be2336b9bbd5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/data/group`

- **Purpose**: Baseline `/etc/group` fixture for a chrooted `useradd --root` test case; defines pre-existing groups before running user-management operations.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, etc.).
  - `myuser:x:424242:` and `foo:x:1000:` provide high/custom and normal GID occupancy.
- **Dependencies**:
  - Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
  - Consumed by `useradd`/`groupadd` logic in shadow test harness.
- **Integration role**: Establishes ID-allocation collision space so tests can verify default group selection/creation behavior under `--root`.
- **Risks**:
  - Any missing group counterpart in `gshadow` may cause parser or update failures.
  - Nonstandard pre-used IDs can hide assumptions in allocation tests.
- **Study notes**:
  - Includes intentionally mixed ranges (system, regular, very high IDs) to stress allocation policy.
  - Presence of `foo` and `myuser` suggests prior state simulation, not pristine system state.

### FILE: `sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/data/gshadow`

- **Purpose**: Baseline `/etc/gshadow` fixture paired with `group`; controls secure group password/admin/member metadata.
- **Important symbols/config**:
  - Mostly `*` (locked/no group password).
  - `foo:!::` explicitly locked.
  - `crontab`, `Debian-exim`, `myuser` use `x` marker.
- **Dependencies**:
  - Group names must mirror `/etc/group` entries.
  - Updated by shadow tools when groups are created/modified.
- **Integration role**: Validates that `useradd` under chroot handles group DB state without corrupting secure group file.
- **Risks**:
  - Marker variation (`*`, `x`, `!`) can trigger different auth semantics; accidental normalization could change test meaning.
  - Name/order drift from `group` can break update routines.
- **Study notes**:
  - Empty admin/member fields throughout keep focus on existence/locking semantics, not membership logic.

### FILE: `sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/data/passwd`

- **Purpose**: Baseline `/etc/passwd` fixture defining existing users before test execution.
- **Important symbols/config**:
  - Standard system/service accounts plus custom entries:
    - `myuser:x:424242:424242::/home/:/bin/sh`
    - `testsuite::424243:424243::/home:/bin/bash` (empty password field in passwd file)
    - `foo:x:1000:1000::/tmp/foo:/bin/sh`
- **Dependencies**:
  - UID/GID cross-check with `group`.
  - Password-aging/auth data should align with `shadow` for shadow-enabled accounts.
- **Integration role**: Provides realistic mixed account set to test user creation defaults and ID/home/shell handling in chroot.
- **Risks**:
  - `testsuite` has no corresponding `shadow` entry in this fixture, which may be intentional edge coverage but can surprise maintainers.
  - `/home/` vs `/home` path differences may expose path-normalization assumptions.
- **Study notes**:
  - Includes disabled service shell (`/bin/false`) and regular shells to exercise policy-independent parsing.

### FILE: `sources/base-system/shadow/tests/chroot/useradd/03_useradd--root_useradd.default/data/shadow`

- **Purpose**: Baseline `/etc/shadow` fixture for password hashes, lock state, and aging fields.
- **Important symbols/config**:
  - Real hash-like entries for `root` and `myuser`.
  - Many service accounts locked with `*`; some with `!` (`Debian-exim`, `foo`).
  - `foo:!:@TODAY@:0:99999:7:12:13849:` uses `@TODAY@` placeholder token.
- **Dependencies**:
  - Must correspond to users in `passwd` (except deliberate edge cases).
  - `@TODAY@` implies preprocessing/substitution by test harness before execution.
- **Integration role**: Lets tests validate that `useradd` under `--root` preserves/updates aging and lock semantics correctly.
- **Risks**:
  - If `@TODAY@` substitution fails, parser may reject non-numeric date field.
  - Inconsistent passwd/shadow user sets can fail strict validation paths.
- **Study notes**:
  - Aging columns are populated (`min/max/warn/inactive/expire`) to ensure test coverage extends beyond simple account creation.

