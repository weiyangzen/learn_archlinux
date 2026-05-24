# Research: sources/base-system/shadow/tests/chroot/grpconv/01_grpconv--root/config/etc/gshadow

Source group: `group-004710-f52f70df5c46`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/grpconv/01_grpconv--root/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for a `grpconv --root` chroot test case; defines group names, GIDs, and member lists before/alongside conversion behavior checks.
- **Important symbols/config**:
  - Format: `group_name:password_field:gid:members`.
  - Password field is `x` for all groups, signaling shadowed group passwords (expected to live in `/etc/gshadow`).
  - Includes common system groups plus `crontab` (101) and `Debian-exim` (102).
  - Member lists are empty throughout.
- **Dependencies**:
  - Parsed by shadow tools (`grpconv`) and standard group database parsers.
  - Must stay consistent with matching entries in `gshadow` and with primary GIDs used by `passwd`.
- **Integration role**: Acts as the non-shadow group source in the chroot fixture; used to verify conversion/synchronization behavior under `--root`.
- **Risks**:
  - Drift between this file and `gshadow` can make tests ambiguous.
  - Missing/duplicate GIDs would change parser/conversion behavior.
- **Study notes**:
  - Check one-to-one entry correspondence with `gshadow`.
  - Validate that GIDs referenced as primary group IDs in `passwd` exist here.

### FILE: `sources/base-system/shadow/tests/chroot/grpconv/01_grpconv--root/config/etc/gshadow`
- **Purpose**: Shadow-group fixture paired with `/etc/group` for the same chroot test scenario.
- **Important symbols/config**:
  - Format: `group_name:encrypted_password:admins:members`.
  - Most entries use `*` (locked/no valid group password).
  - `crontab` and `Debian-exim` use `x` in password field (notable outliers vs rest of file).
  - Admin/member lists are empty.
- **Dependencies**:
  - Consumed by `grpconv`/group-shadow logic.
  - Should align entry-for-entry with `/etc/group`.
- **Integration role**: Provides expected shadow-side state for conversion/sync logic in `grpconv --root` tests.
- **Risks**:
  - Mixed `*`/`x` semantics can hide intent if not asserted explicitly by test expectations.
  - Any mismatch with `/etc/group` can trigger tool repair paths instead of targeted behavior.
- **Study notes**:
  - Confirm why `crontab` and `Debian-exim` differ (`x` vs `*`) in this specific fixture.
  - Verify whether test asserts preservation or normalization of these values.

### FILE: `sources/base-system/shadow/tests/chroot/grpconv/01_grpconv--root/config/etc/passwd`
- **Purpose**: User-account fixture for the chroot environment, supplying UID/GID mappings that interact with group files.
- **Important symbols/config**:
  - Format: `user:passwd:uid:gid:gecos:home:shell`.
  - Mostly system/service accounts; `root` shell is `/bin/bash`.
  - `nobody` uses UID/GID `65534`; `Debian-exim` has `/bin/false`.
  - Password field `x` indicates shadow passwords in `/etc/shadow`.
- **Dependencies**:
  - Must align with `/etc/shadow` entries by username.
  - Primary GIDs should exist in `/etc/group`.
- **Integration role**: Supports coherent NSS-style account context so `grpconv` tests run in realistic chroot data.
- **Risks**:
  - UID/GID inconsistency across files can cause failures unrelated to `grpconv`.
  - Minimal account set may miss edge cases around supplemental memberships.
- **Study notes**:
  - Cross-check every username against `shadow`.
  - Cross-check each primary GID (`gid` column) against `group`.

### FILE: `sources/base-system/shadow/tests/chroot/grpconv/01_grpconv--root/config/etc/shadow`
- **Purpose**: Shadow-password fixture paired with `/etc/passwd` for the chroot test environment.
- **Important symbols/config**:
  - Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an actual hash (`$1$...`, MD5-crypt style); most others are `*` (locked), `Debian-exim` is `!` (disabled).
  - Password-aging fields are populated (`min=0`, `max=99999`, `warn=7`).
- **Dependencies**:
  - Consumed by shadow utilities and account validation logic.
  - Must maintain one-to-one username consistency with `passwd`.
- **Integration role**: Completes account-state realism in the same chroot fixture used for `grpconv --root` tests.
- **Risks**:
  - Real-looking hash material in fixtures can be mistaken for production credentials.
  - Legacy hash scheme (`$1$`) is weak by modern standards, though acceptable for deterministic test data.
- **Study notes**:
  - Treat credentials as test-only artifacts.
  - Verify locked/disabled markers (`*` vs `!`) are intentional for service-account behavior in tests.

