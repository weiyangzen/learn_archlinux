# Research: sources/base-system/shadow/tests/failures/pwunconv/02_pwunconv_open_passwd_failure/config/etc/login.defs

Source group: `group-005454-0806d1572803`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/pwunconv/02_pwunconv_open_passwd_failure/config/etc/group`
- **Purpose**: Group database fixture for a `pwunconv` failure test case.
- **Important symbols/configuration**:
  - Standard system groups (`root`, `daemon`, `tty`, `sudo`, etc.) with classic Debian-like GIDs.
  - Custom test group `foo:x:1000:` aligns with test user `foo` in `passwd`.
  - `nogroup:x:65534:` supports `nobody`-style mappings.
- **Dependencies**:
  - Must stay consistent with `passwd` GID references and `gshadow` group names.
  - Parsed by shadow-utils/NSS-compatible consumers using `name:passwd:GID:members`.
- **Integration role**:
  - Acts as `/etc/group` input in the fixture `config/etc` tree used by this failure scenario.
- **Risks**:
  - Any name/GID drift from `passwd` or `gshadow` can change failure mode (false negatives/positives).
- **Study notes**:
  - No supplementary members are listed; this keeps focus on base parsing and primary-group linkage.

### `sources/base-system/shadow/tests/failures/pwunconv/02_pwunconv_open_passwd_failure/config/etc/gshadow`
- **Purpose**: Secure group database counterpart for the same fixture.
- **Important symbols/configuration**:
  - Most entries use `*` (no valid group password).
  - `crontab` and `Debian-exim` use `x` in password field (notable variation from `*`).
  - Includes `foo:*::` matching the custom `foo` group.
- **Dependencies**:
  - Must mirror group names in `/etc/group`.
  - Consumed by shadow group-management utilities expecting `group:passwd:admins:members`.
- **Integration role**:
  - Provides the secure-group side of the test environment; supports validation of multi-file account DB handling.
- **Risks**:
  - Mismatch with `/etc/group` can trigger different errors than the intended `open passwd` failure.
- **Study notes**:
  - Empty admin/member lists across entries suggest the fixture is intentionally minimal.

### `sources/base-system/shadow/tests/failures/pwunconv/02_pwunconv_open_passwd_failure/config/etc/login.defs`
- **Purpose**: Shadow/login behavior defaults for the test environment.
- **Important symbols/configuration**:
  - Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
  - UID/GID allocation ranges: `UID_MIN 1000..60000`, `GID_MIN 100..60000`.
  - Environment paths: `ENV_SUPATH`, `ENV_PATH`.
  - Security/logging toggles: `FAILLOG_ENAB yes`, `SYSLOG_SU_ENAB yes`, `LOG_UNKFAIL_ENAB no`.
  - `USERGROUPS_ENAB yes`, `DEFAULT_HOME yes`, tty defaults (`TTYGROUP tty`, `TTYPERM 0600`).
- **Dependencies**:
  - Read by shadow utilities (`useradd/usermod/login/su` family), though many keys are PAM-obsoleted.
- **Integration role**:
  - Supplies deterministic policy context so account-tool behavior is reproducible in tests.
- **Risks**:
  - Changes here can silently alter tool behavior even when passwd/group fixtures are unchanged.
- **Study notes**:
  - File explicitly documents Debian/PAM-era semantics; many legacy knobs are comments only.

### `sources/base-system/shadow/tests/failures/pwunconv/02_pwunconv_open_passwd_failure/config/etc/passwd`
- **Purpose**: Public user account database fixture for `pwunconv` scenario.
- **Important symbols/configuration**:
  - Standard system users plus `Debian-exim` and custom `foo` (`uid/gid 1000`).
  - Password field is `x` for all entries, meaning hashes are expected in `/etc/shadow`.
  - Shells include `/bin/sh`, `/bin/false` (for `Debian-exim`), `/bin/bash` for root.
- **Dependencies**:
  - Must align with `/etc/shadow` usernames and `/etc/group` GIDs.
  - `pwunconv` specifically depends on this file as target for merging shadow hashes back.
- **Integration role**:
  - Core file implicated by test name (`open_passwd_failure`), likely the file whose access/open path is being fault-tested.
- **Risks**:
  - Username/order mismatches vs `shadow` can produce merge/parsing errors unrelated to open-failure logic.
- **Study notes**:
  - `foo` and `Debian-exim` are useful sentinels for non-root, locked/service-account handling.

### `sources/base-system/shadow/tests/failures/pwunconv/02_pwunconv_open_passwd_failure/config/etc/shadow`
- **Purpose**: Secure password-aging database paired with `passwd`.
- **Important symbols/configuration**:
  - `root` has an MD5-style hash (`$1$...`), others mostly `*` or `!`.
  - `!` for `Debian-exim` and `foo` indicates locked password entries.
  - Uniform aging fields (`12977/12991`, `0:99999:7`) keep policy stable across users.
- **Dependencies**:
  - Must map 1:1 with `/etc/passwd` names for `pwunconv` merge behavior.
  - Interpretation of `*` vs `!` depends on shadow-utils semantics.
- **Integration role**:
  - Source of password data that `pwunconv` would copy into `/etc/passwd` during unshadowing.
- **Risks**:
  - Hash/lock marker handling is security-sensitive; parser differences across versions can affect expected output.
- **Study notes**:
  - Mixed states (`hash`, `*`, `!`) make this a good fixture for covering multiple account-password states in one run.

