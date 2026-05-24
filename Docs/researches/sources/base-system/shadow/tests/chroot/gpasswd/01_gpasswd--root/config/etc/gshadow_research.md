# Research: sources/base-system/shadow/tests/chroot/gpasswd/01_gpasswd--root/config/etc/gshadow

Source group: `group-004685-b10833f978ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chroot/gpasswd/01_gpasswd--root/config/etc/group`

- **Purpose**: Static `/etc/group` fixture for a chrooted `gpasswd` test run as root. Provides baseline group namespace and GID mapping.
- **Important symbols/configuration**:
  - Standard `group:x:GID:members` format.
  - Broad Debian-like system groups (`root`, `daemon`, `sudo`, `www-data`, `nogroup`, `crontab`, `Debian-exim`).
  - Mostly empty member lists, useful for deterministic membership mutation tests.
- **Dependencies**:
  - Must stay consistent with `/etc/gshadow` group names.
  - GIDs are referenced indirectly by `/etc/passwd` primary group IDs.
- **Integration role**:
  - Acts as the authoritative public group database that `gpasswd` updates (alongside `gshadow`) in the test chroot.
- **Risks**:
  - Any name/GID mismatch with `gshadow` or `passwd` can cause test failures unrelated to `gpasswd` logic.
  - Pre-populated memberships would reduce test clarity.
- **Study notes**:
  - Good fixture pattern: many realistic groups, minimal members, stable IDs.

---

### `sources/base-system/shadow/tests/chroot/gpasswd/01_gpasswd--root/config/etc/gshadow`

- **Purpose**: Companion secure group database fixture for the same `gpasswd --root` test.
- **Important symbols/configuration**:
  - `group:password:admins:members` format.
  - Most entries use `*` (locked/unused group password), while `crontab` and `Debian-exim` use `x`.
  - Empty admins/members fields across entries.
- **Dependencies**:
  - Must mirror `/etc/group` names 1:1 for shadow-utils consistency.
  - `gpasswd` behavior depends on synchronized updates between `group` and `gshadow`.
- **Integration role**:
  - Enables validation that root-driven group admin/member changes respect secure group metadata files.
- **Risks**:
  - Divergence from `/etc/group` can trigger parser/consistency errors and mask real regressions.
  - Mixed `*` vs `x` semantics may be intentional fixture coverage; accidental normalization could alter test meaning.
- **Study notes**:
  - This file is central for testing `gpasswd` write-path correctness, not just read-path parsing.

---

### `sources/base-system/shadow/tests/chroot/gpasswd/01_gpasswd--root/config/etc/passwd`

- **Purpose**: User account fixture for chrooted testing; supplies UID/GID linkage required by group-management operations.
- **Important symbols/configuration**:
  - Standard `user:x:UID:GID:gecos:home:shell`.
  - Includes `root` and typical service/system accounts.
  - `Debian-exim` uses `/bin/false`, reinforcing non-login service-account realism.
- **Dependencies**:
  - Primary GIDs should exist in `/etc/group`.
  - Usernames may be referenced when adding/removing users from groups via `gpasswd`.
- **Integration role**:
  - Provides identity universe that `gpasswd` can validate against when modifying membership.
- **Risks**:
  - Missing users or broken UID/GID mappings can cause negative-path failures not specific to the target feature.
- **Study notes**:
  - Fixture intentionally omits many human users; this keeps tests focused on system-account behavior and deterministic lookups.

---

### `sources/base-system/shadow/tests/chroot/gpasswd/01_gpasswd--root/config/etc/shadow`

- **Purpose**: Secure password-aging fixture for user accounts in the same chroot.
- **Important symbols/configuration**:
  - Standard `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has a real hash (`$1$...` MD5-crypt style), most others are `*` (disabled), `Debian-exim` is `!` (locked).
  - Aging values are mostly uniform (`0:99999:7`), simplifying unrelated variability.
- **Dependencies**:
  - Must align with usernames in `/etc/passwd`.
  - Parsed by shadow-utils libraries used during account/group operations.
- **Integration role**:
  - Ensures complete NSS/shadow account context so `gpasswd` tests run in a realistic minimal root filesystem.
- **Risks**:
  - Real hash material in test fixtures can be flagged by security scanners even when non-production.
  - Username drift relative to `passwd` breaks consistency checks.
- **Study notes**:
  - Presence of one valid root hash plus otherwise locked entries is a common strategy to keep auth data realistic but controlled.

