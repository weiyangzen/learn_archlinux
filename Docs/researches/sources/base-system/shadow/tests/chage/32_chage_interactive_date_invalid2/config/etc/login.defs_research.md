# Research: sources/base-system/shadow/tests/chage/32_chage_interactive_date_invalid2/config/etc/login.defs

Source group: `group-004639-bd74b31b7e80`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose:** Static `/etc/group` fixture for the `chage` test environment; provides baseline system groups plus a few extra entries.
- **Important symbols/config:** Standard Debian-like GID map (`root:0`, `sudo:27`, `users:100`, `nogroup:65534`), plus `foo:x:1000:`.
- **Dependencies:** Consumed by libc/NSS lookups and tools that resolve GID/group names; paired with `gshadow`.
- **Integration role:** Mostly environmental completeness for the test root; `chage` does not primarily depend on group data, but account tooling often expects a valid group database.
- **Risks:** `passwd` users use GID `424242`, which is not present here; any test path requiring strict primary-group resolution could behave differently from a fully consistent system.
- **Study notes:** No member lists are populated; this file is minimal and likely intentionally not the focus of this test case.

### `config/etc/gshadow`
- **Purpose:** Shadowed group database companion to `group`.
- **Important symbols/config:** Most entries locked with `*`; `crontab` and `Debian-exim` use `x`; no admins/members assigned.
- **Dependencies:** Used by shadow/group-management utilities when secure group metadata is needed.
- **Integration role:** Completes expected `/etc` account files for test isolation; likely not central to `chage` behavior.
- **Risks:** If any test unexpectedly manipulates group passwords/admin lists, this sparse setup may hide edge cases.
- **Study notes:** Entry coverage mirrors `group`, including `foo`, which helps avoid missing-file/missing-entry failures.

### `config/etc/login.defs`
- **Purpose:** Global shadow-suite defaults used by account tools in the fixture.
- **Important symbols/config:**  
  - Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`  
  - UID/GID allocation ranges: `UID_MIN 1000`, `GID_MIN 100`  
  - Misc auth/session defaults: `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60`, `ENV_PATH`, `ENV_SUPATH`
- **Dependencies:** Read by shadow utilities (including `chage` for default policy context) and related account-management commands.
- **Integration role:** Supplies deterministic policy baseline so interactive/date validation behavior is tested against known defaults.
- **Risks:** Many options are PAM-obsoleted; behavior may vary across builds if binaries prioritize PAM or internal defaults differently.
- **Study notes:** The file is intentionally verbose/commented; only a small subset likely influences this specific `chage` interactive invalid-date scenario.

### `config/etc/passwd`
- **Purpose:** User identity database fixture for selecting accounts under test.
- **Important symbols/config:**  
  - System users plus `myuser1`…`myuser7` with UIDs `424242`–`424248`  
  - Test users share primary GID `424242` and shell `/bin/bash`
- **Dependencies:** `chage` resolves target accounts via this file before applying/reading shadow aging fields.
- **Integration role:** Provides multiple near-identical test principals so only shadow aging field differences drive behavior.
- **Risks:** Primary GID `424242` is absent from `group`; commands that require full passwd/group consistency may fail or emit warnings in other contexts.
- **Study notes:** `Debian-exim` is non-login (`/bin/false`), reinforcing this fixture as a mixed realistic+synthetic account set.

### `config/etc/shadow`
- **Purpose:** Core aging/password-state fixture for `chage` tests; contains the values most relevant to date validation logic.
- **Important symbols/config:**  
  - Field format: `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`  
  - `myuser1` baseline aging (`12991:0:99999:7`)  
  - `myuser2` altered policy (`min=1`, `max=99996`, `warn=5`)  
  - `myuser3`–`myuser7` vary `inactive`/`expire` combinations (`0` and `1`) to exercise boundary semantics
- **Dependencies:** Directly read/modified by `chage`; interacts with defaults from `login.defs`.
- **Integration role:** Primary data plane for this test case (`32_chage_interactive_date_invalid2`), likely validating rejection/handling of invalid interactive date inputs against existing aging state.
- **Risks:** Day-count integers are absolute epoch-day values; tests can become brittle if code assumes different parsing/formatting conventions. Mixed sentinel-like values (`0`, `1`, empty) can be interpreted differently across implementations.
- **Study notes:** This is the most important file for understanding expected assertions in this test; differences across `myuser*` entries are deliberate test vectors.

