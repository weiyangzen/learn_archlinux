# Research: sources/base-system/shadow/tests/chroot/lastlog/01_lastlog--root/config/etc/gshadow

Source group: `group-004720-1496320ff45d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/chroot/lastlog/01_lastlog--root/config/etc/group`

- **Purpose**: Group database fixture for a chrooted `lastlog` test case targeting `root` behavior.
- **Important configuration/symbols**:
  - Standard `/etc/group` format: `name:passwd:GID:members`.
  - System groups with low GIDs (`root`=0, `daemon`=1, etc.), plus service groups (`www-data`, `Debian-exim`).
  - `crontab` and `Debian-exim` present with explicit GIDs `101` and `102`.
- **Dependencies**:
  - Must align with `/etc/passwd` primary GIDs.
  - Pairs with `/etc/gshadow` for secure group metadata.
- **Integration role**:
  - Supplies deterministic group resolution during test execution in isolated chroot.
  - Helps ensure account/group lookup paths work without host contamination.
- **Risks**:
  - Hardcoded IDs are distro-era specific; portability assumptions may break on differing baselines.
  - Membership fields are empty, so supplementary-group scenarios are not exercised.
- **Study notes**:
  - Cross-check each passwd user’s primary GID exists here.
  - Note that `nobody` in passwd maps to `nogroup` (GID 65534), which is present.

## `sources/base-system/shadow/tests/chroot/lastlog/01_lastlog--root/config/etc/gshadow`

- **Purpose**: Secure group-shadow fixture matching the test’s `/etc/group`.
- **Important configuration/symbols**:
  - `/etc/gshadow` format: `group:passwd:admins:members`.
  - Most entries use `*` (locked/no direct group password use).
  - `crontab` and `Debian-exim` use `x` in password field, indicating managed placeholder semantics.
- **Dependencies**:
  - Group names must stay in sync with `/etc/group`.
- **Integration role**:
  - Enables shadow-aware group parsing paths during chroot test runs.
- **Risks**:
  - Any divergence from `/etc/group` can produce lookup/auth inconsistencies in tests.
- **Study notes**:
  - Verify one-to-one name parity with `/etc/group`.
  - Empty admin/member columns mean no delegated group-admin behavior is covered.

## `sources/base-system/shadow/tests/chroot/lastlog/01_lastlog--root/config/etc/passwd`

- **Purpose**: User account fixture for chroot test environment.
- **Important configuration/symbols**:
  - `/etc/passwd` format: `user:passwd:UID:GID:gecos:home:shell`.
  - `root` is UID/GID 0 with `/bin/bash`.
  - Mostly system/service accounts with non-login shells (`/bin/sh`, `/bin/false`).
  - Includes `nobody` (65534) and `Debian-exim` service account.
- **Dependencies**:
  - Password state delegated to `/etc/shadow` via `x`.
  - GIDs must resolve via `/etc/group`.
- **Integration role**:
  - Defines account identities used when testing `lastlog` behavior for `root` in a controlled filesystem.
- **Risks**:
  - Fixture is intentionally minimal and old-Debian-flavored; may not reflect modern defaults.
  - Limited shell/home diversity; edge cases (nologin variants, LDAP/NSS users) not represented.
- **Study notes**:
  - Confirm UID/GID coherence with group file.
  - Pay attention that only root appears as interactive admin account here.

## `sources/base-system/shadow/tests/chroot/lastlog/01_lastlog--root/config/etc/shadow`

- **Purpose**: Password-aging and credential-state fixture paired with passwd entries.
- **Important configuration/symbols**:
  - `/etc/shadow` format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has an actual hash (`$1$...` MD5-crypt style), unlike others using `*`/`!`.
  - Most accounts share aging values (`0:99999:7`) and same `lastchg` baseline.
  - `Debian-exim:!` indicates explicitly locked login.
- **Dependencies**:
  - Must match usernames in `/etc/passwd`.
  - Interpreted by shadow utilities under test.
- **Integration role**:
  - Provides deterministic authentication/aging metadata so `lastlog` test can run with known account states.
- **Risks**:
  - Embedded hash is legacy format and should be treated as test-only secret material.
  - Uniform aging values reduce coverage of expiry/warn edge conditions.
- **Study notes**:
  - Validate complete username parity with passwd.
  - Distinguish semantics of `*` vs `!` for locked/non-usable passwords in test expectations.

