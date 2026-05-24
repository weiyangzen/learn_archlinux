# Research: sources/base-system/shadow/tests/chroot/pwunconv/01_pwunconv--root/data/passwd

Source group: `group-004743-29019bf2de3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/pwunconv/01_pwunconv--root/data/passwd`

**Purpose**
- Test fixture for `shadow`’s `pwunconv` chroot test case (`01_pwunconv--root`).
- Represents a synthetic `/etc/passwd` state with mixed password field forms to validate conversion behavior.

**Important symbols / configuration**
- Standard 7-field `passwd` records: `name:passwd:uid:gid:gecos:home:shell`.
- Password-field variants present:
  - Real hash in `passwd` (e.g., `root`, `myuser`): `$1$...` (MD5-crypt style).
  - Locked/system markers: `*`, `!`.
  - Empty password field: `testsuite::424243:...`.
- Identity layout:
  - Canonical system users (`daemon`, `bin`, `www-data`, `nobody`, etc.).
  - High test UIDs/GIDs (`424242`, `424243`) for non-system test users.

**Dependencies**
- Consumed by shadow test harness scripts/binaries for `pwunconv`.
- Implicitly paired with sibling fixture files in same test dataset (likely `shadow`, maybe `group`) for round-trip/account DB consistency checks.

**Integration role**
- Acts as baseline account database input in a chrooted environment.
- Enables assertions that `pwunconv` correctly handles:
  - Existing hashes in `passwd`,
  - Locked/system accounts,
  - Empty password field edge case,
  - Mixed system and non-system users.

**Risks / edge cases**
- Hash algorithm marker `$1$` is legacy; if test expectations assume modern hash defaults, behavior could diverge.
- Empty password entry (`testsuite`) can be security-sensitive in real systems; here it is intentional test coverage.
- UID/GID assumptions may break if harness enforces stricter policy about system/user ID ranges.

**Study notes**
- Focus review on expected pre/post states for `pwunconv`: what entries should remain unchanged vs rewritten.
- Check companion fixture files to confirm whether this file is intended as input-before-conversion or expected-after-conversion snapshot.
- Validate that locked markers (`*`, `!`) are preserved semantics, not normalized unexpectedly.

