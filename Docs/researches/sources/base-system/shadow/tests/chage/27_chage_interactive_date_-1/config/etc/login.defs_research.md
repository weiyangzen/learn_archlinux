# Research: sources/base-system/shadow/tests/chage/27_chage_interactive_date_-1/config/etc/login.defs

Source group: `group-004627-5ce89c0ff816`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chage/27_chage_interactive_date_-1/config/etc/group`
- **Purpose**: Group database fixture for a `chage` interactive test case (`date -1`), providing a realistic `/etc/group` baseline.
- **Important symbols/config**:
  - Standard system groups plus test-local entries like `foo:x:1000:`.
  - `nogroup:x:65534:` present for Debian-like compatibility.
- **Dependencies**:
  - Paired with [`gshadow`](#sourcesbase-systemshadowtestschage27_chage_interactive_date_-1configetcgshadow), and referenced indirectly by users in [`passwd`](#sourcesbase-systemshadowtestschage27_chage_interactive_date_-1configetcpasswd).
- **Integration role**:
  - Supports account/tool behavior consistency while `chage` manipulates shadow aging fields.
- **Risks / anomalies**:
  - Test users in `passwd` use GID `424242`, but this GID is not defined here; likely tolerated in this test, but can cause side effects in tooling that validates primary groups.
- **Study notes**:
  - Mostly environmental scaffolding; not the primary data plane for `chage`, but important to prevent unrelated failures.

### `sources/base-system/shadow/tests/chage/27_chage_interactive_date_-1/config/etc/gshadow`
- **Purpose**: Secure group metadata fixture matching `/etc/group` for test isolation.
- **Important symbols/config**:
  - Most entries use `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x` in password slot (distinct marker pattern in this fixture).
- **Dependencies**:
  - Should stay aligned with `/etc/group` names.
- **Integration role**:
  - Completes NSS/group security context so account-management utilities run in a realistic environment.
- **Risks / anomalies**:
  - Any mismatch with `/etc/group` could trigger unexpected behavior unrelated to `chage`.
- **Study notes**:
  - Not directly targeted by `chage`, but necessary for faithful system-state emulation.

### `sources/base-system/shadow/tests/chage/27_chage_interactive_date_-1/config/etc/login.defs`
- **Purpose**: Global shadow/login policy fixture; provides defaults that `chage` and related tools may consult.
- **Important symbols/config**:
  - Aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
  - UID/GID allocation ranges: `UID_MIN 1000`, `GID_MIN 100`.
  - Security/logging toggles (e.g., `SYSLOG_SU_ENAB yes`, `FAILLOG_ENAB yes`).
- **Dependencies**:
  - Consumed by shadow suite utilities; interacts conceptually with `/etc/shadow` aging fields.
- **Integration role**:
  - Provides policy baseline so test behavior reflects expected distro-like defaults.
- **Risks / anomalies**:
  - Many settings marked PAM-obsoleted; in full systems, PAM may override behavior, but isolated tests may still parse these values.
- **Study notes**:
  - For this case, per-user shadow fields are more decisive than global defaults, but defaults matter for fallback semantics.

### `sources/base-system/shadow/tests/chage/27_chage_interactive_date_-1/config/etc/passwd`
- **Purpose**: User account fixture defining identities tested by `chage`.
- **Important symbols/config**:
  - Test principals: `myuser1`..`myuser7` with UIDs `424242`..`424248`.
  - All test users use shell `/bin/bash`, home `/home`, primary GID `424242`.
- **Dependencies**:
  - Maps usernames to corresponding entries in `/etc/shadow`.
  - Depends on `/etc/group` for primary GID resolution (missing `424242` entry here).
- **Integration role**:
  - Supplies account namespace for selecting and mutating aging data via `chage`.
- **Risks / anomalies**:
  - Missing group definition for GID `424242` can be a latent consistency issue.
- **Study notes**:
  - Naming sequence (`myuser1..7`) suggests matrix-style aging scenarios mapped in `/etc/shadow`.

### `sources/base-system/shadow/tests/chage/27_chage_interactive_date_-1/config/etc/shadow`
- **Purpose**: Core test data for password-aging behavior; this is the main file `chage` reads/writes.
- **Important symbols/config**:
  - Field layout: `login:hash:lastchg:min:max:warn:inactive:expire:flag`.
  - Test differentiation:
    - `myuser2`: non-default `min/max/warn` (`1/99996/5`) for boundary behavior.
    - `myuser3`/`myuser4`: `expire` set to `0` and `1` respectively.
    - `myuser5`/`myuser6`/`myuser7`: `inactive` set to `0` or `1` variants.
  - Dates are day counts since Unix epoch (shadow format).
- **Dependencies**:
  - Joined with `/etc/passwd` usernames.
  - Interpreted under policy context from `login.defs`.
- **Integration role**:
  - Primary integration surface for `27_chage_interactive_date_-1`; likely validates how interactive `-1` clears or normalizes `inactive/expire` date-like fields.
- **Risks / anomalies**:
  - MD5-style hashes (`$1$...`) are weak by modern standards, but appropriate as static test fixtures.
  - `myuser6` and `myuser7` appear identical in aging tail fields, possibly intentional control/redundancy.
- **Study notes**:
  - Focus review/testing on transitions between `0`, `1`, empty, and `-1` input semantics for `inactive`/`expire`, since those are explicitly represented here.

