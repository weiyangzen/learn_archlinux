# Research: sources/base-system/shadow/tests/failures/pwconv/02_pwconv_open_shadow_failure/config/etc/login.defs

Source group: `group-005439-1076de51b37a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Fixture group database for a `pwconv` failure test case (`02_pwconv_open_shadow_failure`), modeling a Debian-like baseline plus test user/group `foo`.
- **Important symbols/config**:
  - Standard system groups (`root`, `daemon`, `sudo`, etc.) with fixed low GIDs.
  - `foo:x:1000:` aligns with user `foo` in `passwd`.
  - Uses `x` in password field, indicating group secrets are expected in `gshadow`.
- **Dependencies**:
  - Must stay consistent with `gshadow` group names.
  - GID mappings must match `passwd` primary GIDs.
- **Integration role**: Provides realistic `/etc/group` context so shadow tools run in a near-real system layout during failure-path testing.
- **Risks / study notes**:
  - Any drift vs `gshadow` (missing/extra group) can cause unrelated failures.
  - File itself is likely not the failure trigger, but fixture consistency is critical for isolating `shadow` open errors.

### `config/etc/gshadow`
- **Purpose**: Shadowed group-password companion for the `group` fixture.
- **Important symbols/config**:
  - One entry per group from `/etc/group`, including `foo`.
  - Mostly `*` (locked/unusable group passwords); `crontab` and `Debian-exim` use `x`.
- **Dependencies**:
  - Name-level 1:1 correspondence with `/etc/group`.
  - Parsed by shadow/group utilities expecting canonical `name:passwd:admins:members` format.
- **Integration role**: Completes the account DB fixture set so tests run with both public and shadow group files present.
- **Risks / study notes**:
  - Mixed `*` vs `x` markers are intentional-looking fixture data; changing them may alter auth semantics.
  - Missing correspondence with `/etc/group` can mask the intended `pwconv` failure mode.

### `config/etc/login.defs`
- **Purpose**: Baseline shadow-suite configuration file included in fixture root.
- **Important symbols/config**:
  - Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
  - UID/GID allocation bounds: `UID_MIN 1000`, `GID_MIN 100`.
  - Paths and behavior flags (`MAIL_DIR`, `ENV_PATH`, `FAILLOG_ENAB`, `USERGROUPS_ENAB`, etc.).
- **Dependencies**:
  - Read by multiple shadow utilities; exact usage by `pwconv` is partial/implementation-dependent.
  - Interacts with PAM-era defaults; many options explicitly marked obsolete.
- **Integration role**: Supplies predictable policy defaults so utility behavior is deterministic in test environment.
- **Risks / study notes**:
  - Contains many Debian comments/legacy knobs; only a subset may influence this specific test.
  - If `pwconv` ignores most of these, edits here may create noise without affecting the target failure.

### `config/etc/passwd`
- **Purpose**: Public account database fixture that `pwconv` uses as source input.
- **Important symbols/config**:
  - Password field is `x` for all entries, meaning password hashes should live in `/etc/shadow`.
  - Includes system accounts and `foo:x:1000:1000::/nonexistent:/bin/sh`.
  - `Debian-exim` uses `/bin/false`; `foo` has non-login-like home `/nonexistent`.
- **Dependencies**:
  - Username set should match `/etc/shadow` entries for conversion/verification logic.
  - Primary GIDs must exist in `/etc/group` (`foo`→1000, `nobody`→65534 via `nogroup`).
- **Integration role**: Core input for `pwconv`; conversion logic cross-checks this file against `shadow`.
- **Risks / study notes**:
  - Any user mismatch vs `/etc/shadow` can trigger behavior different from “open shadow failure.”
  - Existing `x` fields imply conversion may be no-op for many users unless other conditions are forced by harness.

### `config/etc/shadow`
- **Purpose**: Shadow password database fixture and likely focal file for this failure scenario.
- **Important symbols/config**:
  - Root has an MD5-crypt hash (`$1$...`), others mostly `*` (locked) or `!` (disabled login).
  - Aging fields are populated (`lastchg:min:max:warn` pattern).
  - Contains entries for all users in `/etc/passwd`, including `foo`.
- **Dependencies**:
  - Must remain synchronized with `/etc/passwd` usernames.
  - Access/locking behavior (`open`, permission, lockfile path) is external to file content and likely controlled by test harness.
- **Integration role**: Target file `pwconv` attempts to open/update; this test directory name indicates failure is expected at open stage.
- **Risks / study notes**:
  - File content alone does not explain “open failure”; expected trigger is probably permissions, ownership, path remap, or injected I/O fault not shown here.
  - When studying the test, inspect harness scripts for chmod/chown/mount/fault injection around this file.

