# Research: sources/base-system/shadow/tests/chroot/userdel/01_userdel--root/config/etc/gshadow

Source group: `group-004773-bfd39a809d48`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Baseline group database for the chroot test fixture used by `userdel --root`; defines system/service groups and GIDs before mutations.
- **Important symbols/config**:
  - Format: `group:passwd:GID:members`.
  - Mostly empty member lists; includes key groups like `root (0)`, `users (100)`, `nogroup (65534)`, and service groups (`www-data`, `Debian-exim`).
  - `shadow:x:42:` present, relevant to shadow suite expectations.
- **Dependencies**:
  - Must stay consistent with `passwd` primary GIDs and with `gshadow` group names.
  - Consumed by libc/NSS lookups and shadow tools (`userdel`, `groupdel`, etc.) inside chroot.
- **Integration role**: Acts as canonical pre-test state to verify whether account-deletion logic updates related group data correctly.
- **Risks**:
  - Inconsistency with `passwd`/`gshadow` can cause false failures.
  - Empty member fields may hide supplementary-group cleanup behavior unless tests add members dynamically.
- **Study notes**:
  - No normal user account exists here; dataset is service/system-oriented.
  - Presence of Debian-style defaults suggests fixture portability against distro-like account layouts.

### `config/etc/gshadow`
- **Purpose**: Secure group database mirror for the same fixture; validates shadow-aware group handling during user deletion.
- **Important symbols/config**:
  - Format: `group:password:admins:members`.
  - Most groups use `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x`, indicating password field delegation semantics consistent with split group files.
- **Dependencies**:
  - Group names must match `group` exactly.
  - Shadow tools may read/write both `group` and `gshadow`; test correctness depends on synchronized updates.
- **Integration role**: Ensures `userdel --root` behavior is checked against both public and shadow group stores, not just `/etc/group`.
- **Risks**:
  - Divergence from `group` (missing/extra entries) can break tool assumptions.
  - `admins/members` empty across file means this fixture alone won’t exercise complex group-admin/member edge cases.
- **Study notes**:
  - This is a “minimal valid” gshadow baseline, optimized for deterministic parser/tool behavior.

### `config/etc/passwd`
- **Purpose**: Account database fixture for chrooted `userdel` tests; supplies user identities, UIDs/GIDs, homes, and shells.
- **Important symbols/config**:
  - Format: `user:passwd:UID:GID:gecos:home:shell`.
  - Contains only root/system/service users (`root`, `daemon`, `www-data`, `Debian-exim`, etc.), plus `nobody`.
  - `Debian-exim` shell is `/bin/false`; many service accounts use `/bin/sh`.
- **Dependencies**:
  - Primary GIDs should exist in `group`.
  - Corresponding login/password records expected in `shadow`.
  - `userdel --root` will operate on this file path inside test chroot rather than host `/etc/passwd`.
- **Integration role**: Primary identity source that deletion logic edits; central artifact for verifying account removal side effects.
- **Risks**:
  - No regular interactive user entry may limit direct “delete human user” scenario coverage unless created during test steps.
  - If UIDs/GIDs drift from paired files, test behavior may reflect fixture corruption instead of tool bugs.
- **Study notes**:
  - Fixture appears intentionally conservative, emphasizing system-account safety paths in deletion tooling.

### `config/etc/shadow`
- **Purpose**: Password-aging/auth metadata for the passwd entries in the chroot fixture.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an MD5-crypt hash (`$1$...`), others mostly `*` (disabled) and `Debian-exim` uses `!` (locked).
  - Aging values are mostly uniform (`0:99999:7` after `lastchg`), simplifying deterministic comparisons.
- **Dependencies**:
  - Usernames must align with `passwd`.
  - Parsed and rewritten by shadow utilities when account lifecycle commands run.
- **Integration role**: Verifies whether `userdel --root` removes/retains shadow entries correctly and safely for system users.
- **Risks**:
  - Legacy MD5 hash for root is test-only acceptable but weak if mistaken for production guidance.
  - Uniform aging fields reduce coverage of expiration/inactive edge cases.
- **Study notes**:
  - Presence of mixed lock markers (`*` vs `!`) is useful for parser-path robustness in deletion workflows.

