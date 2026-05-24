# Research: sources/base-system/shadow/tests/usertools/usermod/50_usermod_change_uid+move_homedir/config/etc/gshadow

Source group: `group-008213-080c3995a7ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/usermod/50_usermod_change_uid+move_homedir/config/etc/group`

- **Purpose**: Seed `/etc/group` state for a `usermod` test that changes `foo`’s UID and moves its home directory.
- **Important symbols/config**
  - `users:x:100:foo` adds `foo` as a supplementary member of group `users` (GID 100).
  - `foo:x:1000:` defines primary-style per-user group `foo` (GID 1000).
  - Standard low-number system groups (`root`, `daemon`, `www-data`, etc.) model realistic distro baseline.
- **Dependencies**
  - Must align with `passwd` (`foo` has primary GID `1000`).
  - Should align with `gshadow` entries for same group names.
- **Integration role**
  - Provides group membership context to verify whether `usermod` operations preserve supplementary memberships while UID/home are changed.
- **Risks**
  - If test expects only UID/home updates, unintended group-file rewrites could cause false failures.
  - Numeric-ID collisions would invalidate assumptions, but none are visible in this fixture.
- **Study notes**
  - Key assertion target is likely persistence of `foo` in `users` plus existence of `foo` group after mutation.

---

### FILE: `sources/base-system/shadow/tests/usertools/usermod/50_usermod_change_uid+move_homedir/config/etc/gshadow`

- **Purpose**: Shadow-group companion to `group`, defining secure group metadata for the same fixture.
- **Important symbols/config**
  - Most entries use `*` (no group password); `crontab` and `Debian-exim` use `x`.
  - `users:*::` and `foo:*::` exist, matching group names in `/etc/group`.
- **Dependencies**
  - Name set must stay in sync with `/etc/group`; missing/misaligned entries can break shadow-utils expectations.
- **Integration role**
  - Ensures `usermod` test runs in an environment with both visible and shadow group databases present.
- **Risks**
  - Inconsistent `group`/`gshadow` updates during test execution can expose parser/update edge cases.
- **Study notes**
  - No explicit admins/members in gshadow fields; effective memberships are carried by `/etc/group`.

---

### FILE: `sources/base-system/shadow/tests/usertools/usermod/50_usermod_change_uid+move_homedir/config/etc/passwd`

- **Purpose**: Primary account database fixture, including target user `foo`.
- **Important symbols/config**
  - `foo:x:1000:1000::/home/foo:/bin/false` is the test subject baseline:
    - UID `1000`, GID `1000`
    - Home `/home/foo` (expected to move in this scenario)
    - Non-login shell `/bin/false`
  - Includes common system/service users to emulate real host layout.
- **Dependencies**
  - `foo`’s GID `1000` must map to `foo` group in `/etc/group`.
  - `foo` must have corresponding `/etc/shadow` entry.
- **Integration role**
  - Source of truth for UID and home path fields that `usermod` should mutate.
- **Risks**
  - If test logic assumes login-capable shell, `/bin/false` could alter behavior in auxiliary steps.
- **Study notes**
  - This file likely receives direct post-`usermod` assertions on UID and home path.

---

### FILE: `sources/base-system/shadow/tests/usertools/usermod/50_usermod_change_uid+move_homedir/config/etc/shadow`

- **Purpose**: Password aging/lock state companion to `/etc/passwd`.
- **Important symbols/config**
  - `foo:!:12977:0:99999:7:::` indicates `foo` is locked (`!`) with standard aging fields.
  - `Debian-exim:!` similarly locked; many system users use `*`.
  - `root` has an actual hash, making fixture realistic but not focused on auth testing.
- **Dependencies**
  - Entry names must match `/etc/passwd`; `foo` alignment is required.
- **Integration role**
  - Confirms account exists in shadow DB while UID/home changes are exercised elsewhere.
- **Risks**
  - Tests that accidentally touch password/aging fields could fail if they assume unchanged shadow semantics across `usermod` operations.
- **Study notes**
  - For this scenario, shadow content is mostly control data; primary mutation interest remains in `passwd` (and filesystem home relocation).

