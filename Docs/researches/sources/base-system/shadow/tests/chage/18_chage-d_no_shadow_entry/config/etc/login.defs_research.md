# Research: sources/base-system/shadow/tests/chage/18_chage-d_no_shadow_entry/config/etc/login.defs

Source group: `group-004600-b03fffbdfaa2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chage/18_chage-d_no_shadow_entry/config/etc/group`
- **Purpose:** Fixture group database for the `chage` test scenario; provides canonical system groups plus test group `foo:x:1000:`.
- **Important symbols/config:**
  - Standard low GID system groups (`root`, `daemon`, `tty`, etc.).
  - `users:x:100:` and `nogroup:x:65534:` establish typical baseline semantics.
  - Test principal group: `foo` with GID `1000`.
- **Dependencies:** Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
- **Integration role:** Lets test environment resolve user/group ownership and validate behavior when account metadata is partially inconsistent elsewhere.
- **Risks:** If GIDs drift from `passwd`, test failures may look like `chage` issues but actually be identity-mapping fixture bugs.
- **Study notes:** Cross-check this file with `passwd` (`foo` UID/GID) and `gshadow` (same group name set).

### `sources/base-system/shadow/tests/chage/18_chage-d_no_shadow_entry/config/etc/gshadow`
- **Purpose:** Secure group database companion for `group` in the test fixture.
- **Important symbols/config:**
  - Most entries use `*` (locked/no usable group password).
  - `crontab` and `Debian-exim` use `x`, indicating password data expected elsewhere/placeholder semantics.
  - `foo:*::` exists, matching `group`.
- **Dependencies:** Name-level alignment with `/etc/group` is required for parser consistency.
- **Integration role:** Ensures group-security layer is present so tests isolate `chage`/shadow-user behavior rather than failing on missing group shadow data.
- **Risks:** Divergence from `/etc/group` can trigger unrelated parser/account-management errors.
- **Study notes:** In this fixture, group password behavior is not the focal variable; user shadow state is.

### `sources/base-system/shadow/tests/chage/18_chage-d_no_shadow_entry/config/etc/login.defs`
- **Purpose:** Global Shadow suite policy baseline used by account tools during the test.
- **Important symbols/config:**
  - Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`.
  - ID ranges: `UID_MIN 1000`, `UID_MAX 60000`, `GID_MIN 100`, `GID_MAX 60000`.
  - Session/login behavior knobs (`ENV_PATH`, `ENV_SUPATH`, `LOGIN_RETRIES`, `LOGIN_TIMEOUT`, `DEFAULT_HOME`, `USERGROUPS_ENAB`).
- **Dependencies:** Consumed by shadow utilities (`chage`, `useradd`, related tools) as fallback/default policy.
- **Integration role:** Provides deterministic defaults so test behavior depends on fixture account files rather than host distro settings.
- **Risks:** Large file with many non-test-critical settings; accidental edits can change tool behavior broadly and obscure root cause.
- **Study notes:** For `chage`-focused analysis, prioritize aging-related keys and ignore PAM-obsoleted comments unless debugging unexpected behavior.

### `sources/base-system/shadow/tests/chage/18_chage-d_no_shadow_entry/config/etc/passwd`
- **Purpose:** Primary account database fixture including system users and test user `foo`.
- **Important symbols/config:**
  - `foo:abc:1000:1000::/nonexistent:/bin/sh` has a direct passwd hash field (`abc`) despite shadow being present.
  - Standard system users map to expected low UIDs/GIDs.
  - `nobody` and service users (`Debian-exim`) reflect realistic distro-style entries.
- **Dependencies:** Must align with `shadow` usernames and with group IDs in `group`.
- **Integration role:** Source of account identity for `chage`; mismatch with `shadow` is central to this test family.
- **Risks:** Mixed password conventions (`*`, literal `abc`, `/bin/false`) can affect auth-related tooling if test accidentally invokes broader login paths.
- **Study notes:** Compare user list against `shadow`: at least one passwd user (`bin`) has no shadow entry, likely the intended edge case.

### `sources/base-system/shadow/tests/chage/18_chage-d_no_shadow_entry/config/etc/shadow`
- **Purpose:** Secure password/aging database fixture for `chage` behavior validation.
- **Important symbols/config:**
  - Aging fields mostly `:12977:0:99999:7:::` (or similar), giving consistent baseline.
  - `foo:!:` locks `foo` in shadow, while `passwd` still has `abc` in field 2.
  - **Notably missing** entry for `bin` (present in `passwd`), matching the “no shadow entry” scenario name.
- **Dependencies:** Parsed together with `passwd`; user presence mismatch drives edge-case behavior.
- **Integration role:** Core file for this case: exercises how `chage -d` handles users lacking shadow records.
- **Risks:** If fixture accidentally adds the missing user back into shadow, the test loses its target condition.
- **Study notes:** This file likely encodes the primary assertion condition; preserve exact username set and ordering when modifying fixtures.

