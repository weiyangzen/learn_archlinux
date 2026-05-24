# Research: sources/base-system/shadow/tests/failures/groupmod/09_groupmod_-n_no_passwd_open_failure/config/etc/login.defs

Source group: `group-005320-8f2455c603d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Fixture group database for a `groupmod` failure test case (`09_groupmod_-n_no_passwd_open_failure`), providing baseline group names/GIDs.
- **Important symbols/config:**
  - Standard system groups (`root`, `daemon`, …) with expected low GIDs.
  - `foo:x:1000:` is the key non-system group under test.
- **Dependencies:** Parsed with `/etc/group` semantics by shadow tools/test harness; paired with `gshadow`, `passwd`, `shadow`.
- **Integration role:** Supplies the source group entry likely targeted by `groupmod -n` rename flow.
- **Risks:** If `foo`/GID `1000` is changed unexpectedly, test intent may drift; broad system-group content can hide minimal reproducer signal.
- **Study notes:** Compare with `passwd` where user `baz` has primary GID `1000`, establishing cross-file linkage by numeric GID.

### `config/etc/gshadow`
- **Purpose:** Shadow-group companion fixture for the same rename/failure scenario.
- **Important symbols/config:**
  - Matching entries for all groups, including `foo:*::`.
  - Mixed password markers (`*` and `x`, e.g., `crontab:x::`, `Debian-exim:x::`).
- **Dependencies:** Must stay name-synchronized with `/etc/group`; consumed by shadow suite group APIs.
- **Integration role:** Ensures `groupmod` rename path must consider both public and shadow group databases.
- **Risks:** Name mismatch with `/etc/group` would create unrelated failure modes; marker differences (`*` vs `x`) may affect auth-path edge behavior in other tests.
- **Study notes:** Verify `foo` rename handling updates both files atomically in success-path tests.

### `config/etc/login.defs`
- **Purpose:** Full login/shadow configuration fixture used by account-management tools during test execution.
- **Important symbols/config:**
  - `GID_MIN 100`, `GID_MAX 60000`; `UID_MIN 1000`, `UID_MAX 60000`.
  - `USERGROUPS_ENAB yes`, password-aging defaults, logging and PATH defaults.
- **Dependencies:** Parsed by shadow utilities (`groupadd/groupmod/useradd/usermod` family) for policy defaults.
- **Integration role:** Provides deterministic policy context so the failure under test is about file-open behavior, not missing defaults.
- **Risks:** Large, distro-style config includes many irrelevant knobs; accidental edits can change tool behavior globally across tests.
- **Study notes:** For this case, GID/UID ranges and `USERGROUPS_ENAB` are the most relevant settings to sanity-check.

### `config/etc/passwd`
- **Purpose:** User account fixture paired with group data for rename/open-failure behavior.
- **Important symbols/config:**
  - `baz:x:1000:1000::/nonexistent:/bin/sh` links to group GID `1000` (`foo` in `/etc/group`).
  - Standard system users plus `Debian-exim`.
- **Dependencies:** Parsed by passwd APIs and shadow tools; linked to `/etc/shadow` by username.
- **Integration role:** Enables testing interactions where group changes may require passwd database access/locking.
- **Risks:** Username/group-name asymmetry (`baz` user vs `foo` group) can be misread; changing GID `1000` breaks intended linkage.
- **Study notes:** This file is central to the test name’s “no passwd open failure” condition.

### `config/etc/shadow`
- **Purpose:** Shadow-password fixture corresponding to `passwd` entries.
- **Important symbols/config:**
  - Entries exist for all users, including `baz:!` and `Debian-exim:!` (locked passwords).
  - Root has hashed password; most system users use `*`.
- **Dependencies:** Must remain username-synchronized with `/etc/passwd`; consumed by shadow authentication/account tooling.
- **Integration role:** Completes realistic account DB set so tests run in a consistent shadow-enabled environment.
- **Risks:** User mismatch with `passwd` would introduce unrelated account-db errors; real-looking hash material may confuse scope (it is fixture data).
- **Study notes:** Not likely the primary failure trigger here, but required for coherent NSS/shadow test environment.

