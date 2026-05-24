# Research: sources/base-system/shadow/tests/chroot/pwunconv/01_pwunconv--root/config_chroot/etc/login.defs

Source group: `group-004742-fd000b7cc59b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `etc/group` (config_chroot)
- **Purpose:** Baseline group database fixture for the `pwunconv` chroot test.
- **Important symbols/config:** Standard system groups (`root`, `daemon`, etc.), Debian-style service groups (`www-data`, `Debian-exim`), and test-specific `myuser:x:424242:`.
- **Dependencies:** Must align with `passwd` GIDs and with `gshadow` group names.
- **Integration role:** `pwunconv`/related shadow tools use this as the canonical non-shadow group map.
- **Risks/oddities:** `testsuite` primary GID `424243` (from `passwd`) is not present here; this intentional inconsistency may exercise error-handling paths.
- **Study notes:** Good fixture for validating behavior when local/test users are mixed into a mostly distro-like system group set.

### `etc/gshadow` (config_chroot)
- **Purpose:** Shadowed group-password metadata paired with `etc/group`.
- **Important symbols/config:** Most entries use `*` (no group password login), while a few (`crontab`, `Debian-exim`, `myuser`) use `x`.
- **Dependencies:** Name-for-name correspondence with `group`; consumed by group shadow utilities (e.g., `grpconv`/`grpunconv` family).
- **Integration role:** Provides the “shadow side” that may be merged back into `group` during unshadow operations.
- **Risks/oddities:** Mixed `*` vs `x` states can expose conversion edge cases; missing memberships/admin lists keep focus on password-field handling.
- **Study notes:** This file is clearly crafted to test transformation semantics, not realistic admin/member management.

### `etc/login.defs` (config_chroot)
- **Purpose:** Default policy/config input for shadow/login utilities inside the chroot test environment.
- **Important symbols/config:** `MAIL_DIR`, `ENV_SUPATH`, `ENV_PATH`, `UMASK 022`, password aging (`PASS_MAX_DAYS`, etc.), UID/GID allocation ranges, and several PAM-obsoleted notes.
- **Dependencies:** Read by shadow tools (`useradd`, `login`-adjacent behavior), with many settings overridden by PAM in real systems.
- **Integration role:** Stabilizes tool defaults so tests run with predictable policy context.
- **Risks/oddities:** Legacy/obsoleted options remain in comments; could mislead if interpreted as active behavior.
- **Study notes:** Mostly environmental scaffolding; not the core `pwunconv` data path, but useful for reproducibility.

### `etc/passwd` (config_chroot)
- **Purpose:** Primary account database fixture for the chroot test.
- **Important symbols/config:** Typical system accounts plus `myuser` and `testsuite`; password field is `x` for shadowed users, but `testsuite` has empty password field (`::`).
- **Dependencies:** UID/GID consistency with `group`; shadow linkage with `shadow` file.
- **Integration role:** `pwunconv` target output should place password hashes back here from `shadow`.
- **Risks/oddities:** `testsuite` exists only in `passwd` (no matching `shadow` entry shown), and its GID `424243` is absent in `group`; these are likely deliberate edge conditions.
- **Study notes:** Key fixture for checking how unshadow conversion handles mixed states (shadowed, locked, and already-unshadowed accounts).

### `etc/shadow` (config_chroot)
- **Purpose:** Shadow password/aging database paired with `passwd`.
- **Important symbols/config:** MD5-hashed passwords for `root` and `myuser` (`$1$...`), `*` for non-login/system accounts, `!` lock for `Debian-exim`, standard aging fields.
- **Dependencies:** Account name alignment with `passwd`; processed directly by `pwunconv`.
- **Integration role:** Source of truth for password hashes before unshadowing; expected to be merged into `passwd` by `pwunconv`.
- **Risks/oddities:** Contains real-looking static hashes (test-only), and lacks `testsuite` entry despite `testsuite` in `passwd`.
- **Study notes:** Most relevant file for this case: it encodes the conversion inputs and edge states (`hash`, `*`, `!`) that `pwunconv` must map correctly.

