# Research: sources/base-system/shadow/tests/chroot/chage/01_chage--root/config/etc/gshadow

Source group: `group-004658-0a6f112797d0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chroot/chage/01_chage--root/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for a chrooted `chage --root` test case; defines group database content the toolchain reads inside test root.
- **Important symbols/config**:
  - Standard Debian-like system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`, etc.).
  - Numeric GIDs are explicit and stable (e.g., `root:0`, `users:100`, `nogroup:65534`).
  - Empty member lists for all groups (4th field blank), so tests are about existence/IDs rather than membership behavior.
- **Dependencies**:
  - Must stay consistent with `/etc/passwd` primary GIDs.
  - Must align with `/etc/gshadow` group names.
  - Consumed by libc/NSS file backend and shadow-utils parsers during test execution.
- **Integration role**: Baseline identity namespace for chroot test environment; lets `chage` operate with deterministic account/group metadata.
- **Risks**:
  - UID/GID drift versus `passwd`/`gshadow` can cause false test failures unrelated to `chage`.
  - Distribution-specific group set may hide portability issues if tests assume this exact catalog.
- **Study notes**: Good fixture for validating parser behavior with many legacy/system groups but minimal memberships.

### `sources/base-system/shadow/tests/chroot/chage/01_chage--root/config/etc/gshadow`
- **Purpose**: Companion secure group database fixture for the same chroot test root.
- **Important symbols/config**:
  - Mirrors group names from `/etc/group`.
  - Most entries use `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x`, indicating delegated/placeholder password marker semantics.
  - Admin/member lists are empty (`::` tail).
- **Dependencies**:
  - Name parity with `/etc/group` is required.
  - Parsed by shadow-utils group APIs if secure group data is consulted.
- **Integration role**: Ensures test root has a complete “shadow-style” group DB so account tools don’t fail on missing secure group metadata.
- **Risks**:
  - Mismatch with `/etc/group` can produce lookup/consistency errors.
  - `*` vs `x` marker differences may affect edge-case behavior in tools that inspect group password state.
- **Study notes**: Useful for testing compatibility with mixed lock-marker conventions in historical distro data.

### `sources/base-system/shadow/tests/chroot/chage/01_chage--root/config/etc/passwd`
- **Purpose**: Chroot `/etc/passwd` fixture defining user principals available to `chage` tests.
- **Important symbols/config**:
  - `root` is the only interactive/admin account (`/bin/bash`, UID/GID 0).
  - Mostly system/service accounts with `/bin/sh`; `Debian-exim` is non-login (`/bin/false`).
  - `nobody` uses UID/GID `65534`.
  - Primary GIDs correspond to `/etc/group`.
- **Dependencies**:
  - Username parity with `/etc/shadow`.
  - Primary GID references must exist in `/etc/group`.
  - `chage` target resolution depends on this file when operating in `--root` chroot.
- **Integration role**: Canonical account index for test identity operations; `chage` locates users here, then updates/checks aging in `/etc/shadow`.
- **Risks**:
  - Missing shadow counterpart for any passwd user can trigger tool errors.
  - Shell/home differences can unintentionally affect tests if scripts assume login-capable accounts.
- **Study notes**: Fixture is intentionally service-account heavy; likely focuses tests on metadata editing, not interactive login workflows.

### `sources/base-system/shadow/tests/chroot/chage/01_chage--root/config/etc/shadow`
- **Purpose**: Password + password-aging fixture that `chage` primarily reads/writes in this test.
- **Important symbols/config**:
  - `root` has an MD5-crypt hash (`$1$...`), others mostly locked with `*`; `Debian-exim` uses `!`.
  - Aging fields are populated: `lastchg:min:max:warn` commonly `12977:0:99999:7`; root `lastchg` differs (`12991`).
  - Inactivity/expire/reserved fields are empty.
- **Dependencies**:
  - Usernames must match `/etc/passwd`.
  - Parsed/modified by `chage` and shadow-utils library routines under `--root`.
- **Integration role**: Core test-state file for verifying `chage` behavior in chroot mode (reading defaults, showing values, updating aging fields).
- **Risks**:
  - Hard-coded day counters (days since epoch) can be brittle if tests compare absolute values without normalization.
  - Legacy hash format (`$1$`) is weak by modern standards; acceptable for fixture but risky if copied outside tests.
  - Mixed lock markers (`*`/`!`) can change account-state semantics across tools.
- **Study notes**: This is the highest-value file for understanding expected `chage` outcomes; track which fields tests assert before refactoring fixture data.

