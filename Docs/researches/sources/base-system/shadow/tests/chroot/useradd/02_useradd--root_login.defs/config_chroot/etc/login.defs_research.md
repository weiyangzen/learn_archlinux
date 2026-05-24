# Research: sources/base-system/shadow/tests/chroot/useradd/02_useradd--root_login.defs/config_chroot/etc/login.defs

Source group: `group-004752-c48959bcb4c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/useradd/02_useradd--root_login.defs/config_chroot/etc/group`

- **Purpose**: Seed `/etc/group` inside the test chroot with a Debian-like baseline plus test-specific identities before running `useradd --root ...`.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `tty`, `sudo`, etc.) with fixed low GIDs.
  - `users:x:100:` and `nogroup:x:65534:` provide common non-system anchors.
  - Test data: `myuser:x:424242:` pre-exists with high custom GID.
- **Dependencies**:
  - Must stay aligned with `/etc/gshadow` for group name parity.
  - Referenced by `/etc/passwd` primary GIDs (e.g., `myuser` uses GID `424242`).
- **Integration role**:
  - Establishes group namespace and collision conditions for `useradd` behavior under chroot.
- **Risks**:
  - Mismatch with `gshadow` or `passwd` can cause test failures unrelated to `useradd` logic.
  - High explicit IDs may hide allocator behavior if test expectations assume auto-allocation.
- **Study notes**:
  - Presence of `myuser` suggests this fixture tests handling when a same-name account/group may already exist.

---

### FILE: `sources/base-system/shadow/tests/chroot/useradd/02_useradd--root_login.defs/config_chroot/etc/gshadow`

- **Purpose**: Shadow-group companion to `/etc/group` for chrooted test consistency.
- **Important symbols/config**:
  - Most entries are locked (`*`) with empty admin/member lists.
  - `crontab`, `Debian-exim`, `myuser` use `x` as group password marker.
- **Dependencies**:
  - One-to-one group name correspondence with `/etc/group` is expected.
- **Integration role**:
  - Ensures shadow tools can read/write group metadata without format/consistency errors during test runs.
- **Risks**:
  - Divergence from `/etc/group` (missing/extra names) can trigger failure paths not targeted by this test.
- **Study notes**:
  - No supplemental members are defined; fixture emphasizes base structural validity over membership behavior.

---

### FILE: `sources/base-system/shadow/tests/chroot/useradd/02_useradd--root_login.defs/config_chroot/etc/login.defs`

- **Purpose**: Primary config under test; controls `useradd` defaults when invoked with `--root`.
- **Important symbols/config**:
  - `UID_MIN 2000`, `UID_MAX 60000`.
  - `GID_MIN 1500`, `GID_MAX 60000`.
  - `USERGROUPS_ENAB yes` (default per-user group creation behavior).
  - `UMASK 022`, password aging defaults (`PASS_MAX_DAYS 99999`, etc.).
  - `ENV_SUPATH`/`ENV_PATH`, logging knobs, and many PAM-obsoleted commented entries.
- **Dependencies**:
  - Consumed by shadow utilities (`useradd`, `groupadd`, related tools) inside the chroot rootfs.
  - Interacts with existing IDs in `/etc/passwd` and `/etc/group`.
- **Integration role**:
  - Defines allocator and policy boundaries the test likely validates (especially UID/GID selection with preexisting high IDs).
- **Risks**:
  - If test assumptions expect distro defaults, custom `UID_MIN/GID_MIN` here can shift outcomes.
  - Comments note PAM ownership of many auth behaviors; relying on these fields for runtime login semantics would be incorrect.
- **Study notes**:
  - Filename `02_useradd--root_login.defs` indicates this file is the central variable in this scenario.

---

### FILE: `sources/base-system/shadow/tests/chroot/useradd/02_useradd--root_login.defs/config_chroot/etc/passwd`

- **Purpose**: Baseline account database fixture for chrooted `useradd` tests.
- **Important symbols/config**:
  - Standard system users plus:
    - `myuser:x:424242:424242::/home/:/bin/sh` (preexisting high UID/GID account).
    - `testsuite::424243:424243::/home:/bin/bash` (empty password field in `passwd`).
- **Dependencies**:
  - Primary GIDs must exist in `/etc/group`.
  - Password state for most users delegated to `/etc/shadow`.
- **Integration role**:
  - Provides preexisting UID space and name-collision context for `useradd` behavior checks.
- **Risks**:
  - `testsuite` appears in `passwd` but not in provided `shadow`; may intentionally test mixed states, but can also cause tool/path-dependent behavior.
  - Nonstandard home for `myuser` (`/home/`) may affect tests that inspect home directory defaults.
- **Study notes**:
  - Coexistence of very high fixed UIDs (`424242+`) is useful for validating allocator next-ID logic.

---

### FILE: `sources/base-system/shadow/tests/chroot/useradd/02_useradd--root_login.defs/config_chroot/etc/shadow`

- **Purpose**: Secure password/aging fixture paired with `/etc/passwd`.
- **Important symbols/config**:
  - `root` and `myuser` have MD5-hash style passwords (`$1$...`).
  - Most system accounts are locked with `*`; `Debian-exim` is locked with `!`.
  - Aging fields mostly `:12977/12991:0:99999:7:::`.
- **Dependencies**:
  - Username alignment with `/etc/passwd` expected for shadow-managed accounts.
- **Integration role**:
  - Lets shadow tools operate on realistic locked/unlocked account states in chroot.
- **Risks**:
  - `testsuite` exists in `passwd` but lacks a shadow entry here; depending on tool mode, this may be tolerated or treated as inconsistency.
  - Legacy MD5 hashes are weak cryptographically, acceptable for fixture realism but not production guidance.
- **Study notes**:
  - This file appears tuned for structural coverage (mixed lock states, mixed hash/lock markers) more than authentication correctness.

