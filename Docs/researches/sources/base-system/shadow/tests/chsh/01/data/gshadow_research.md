# Research: sources/base-system/shadow/tests/chsh/01/data/gshadow

Source group: `group-004783-da83831b9d2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chsh/01/data/chsh1`
- **Purpose:** Golden output fixture for a `chsh` denial case targeting `myuser`.
- **Important symbols/configuration:** Exact stderr line: `You may not change the shell for 'myuser'.`
- **Dependencies:** Compared by the test harness against actual `chsh` output; relies on message catalog/default English behavior.
- **Integration role:** Validates permission enforcement path in `chsh` test `01` (negative case).
- **Risks:** Brittle to wording, punctuation, quoting style, or localization changes.
- **Study notes:** Because `/bin/bash` and `/bin/sh` are valid in `shells`, this fixture is about authorization, not shell validity.

### `sources/base-system/shadow/tests/chsh/01/data/chsh2`
- **Purpose:** Second golden denial output fixture, same failure class for `myuser2`.
- **Important symbols/configuration:** Exact stderr line: `You may not change the shell for 'myuser2'.`
- **Dependencies:** Test harness string match; assumes stable English diagnostic text.
- **Integration role:** Confirms denial behavior is consistent across another account identity.
- **Risks:** Same localization/text-fragility risk as `chsh1`.
- **Study notes:** Pairing `chsh1`/`chsh2` suggests identity-specific checks are exercised, not a one-off message path.

### `sources/base-system/shadow/tests/chsh/01/data/group`
- **Purpose:** Fixture `/etc/group` snapshot used by the test environment.
- **Important symbols/configuration:** Includes `myuser:x:424242:` and many system groups; no explicit `myuser2` group entry.
- **Dependencies:** Parsed by libc/NSS/group tools during account lookup and permission logic.
- **Integration role:** Provides deterministic group database for `chsh` authorization checks.
- **Risks:** Missing or mismatched group entries can alter behavior across libc/NSS implementations.
- **Study notes:** `myuser2` has primary GID `424242` in `passwd`, so group-name absence for `myuser2` is not necessarily invalid but is a useful edge condition.

### `sources/base-system/shadow/tests/chsh/01/data/gshadow`
- **Purpose:** Fixture `/etc/gshadow` companion for group security metadata.
- **Important symbols/configuration:** System groups mostly `*`; `crontab`, `Debian-exim`, `myuser` have `x`.
- **Dependencies:** Read by shadow-aware group utilities when secure group data is needed.
- **Integration role:** Keeps the fixture set complete/consistent for shadow-enabled tools in tests.
- **Risks:** Inconsistency with `group` can cause test-only failures unrelated to `chsh` logic.
- **Study notes:** No `myuser2` entry, mirroring that this test likely focuses on shell-change authorization rather than group administration.

### `sources/base-system/shadow/tests/chsh/01/data/passwd`
- **Purpose:** Fixture `/etc/passwd` user database for test accounts and system users.
- **Important symbols/configuration:**  
  - `myuser:x:424242:424242::/home:/bin/bash`  
  - `myuser2:x:424243:424242::/home:/bin/sh`
- **Dependencies:** Core input for `chsh` user lookup, UID/GID context, and current shell state.
- **Integration role:** Defines two non-root principals used in the denial scenarios.
- **Risks:** Field-format changes or mismatched UID/GID assumptions can break authorization-path expectations.
- **Study notes:** Both current shells are listed as valid in `shells`, reinforcing that expected failure is permission-related.

### `sources/base-system/shadow/tests/chsh/01/data/shadow`
- **Purpose:** Fixture `/etc/shadow` with password-aging/auth records corresponding to `passwd`.
- **Important symbols/configuration:** `myuser` and `myuser2` have hashed passwords and standard aging fields (`:12991:0:99999:7:::`).
- **Dependencies:** Used by shadow-aware auth/account checks that may be invoked during `chsh`.
- **Integration role:** Supplies complete account state so tests run in a realistic shadow setup.
- **Risks:** Hash/aging parsing differences across builds can influence behavior indirectly.
- **Study notes:** Presence of valid hashes implies these are normal (non-locked) users; denial likely stems from privilege policy, not account lock.

### `sources/base-system/shadow/tests/chsh/01/data/shells`
- **Purpose:** Fixture `/etc/shells` list of permitted login shells.
- **Important symbols/configuration:** Includes `/bin/sh`, `/bin/bash`, `/bin/rbash`, `zsh`, `tcsh`, etc.
- **Dependencies:** Consulted by `chsh` to validate target shell legitimacy.
- **Integration role:** Establishes that standard shells are allowed in this environment.
- **Risks:** Path differences across distros or test hosts can cause false negatives if hardcoded elsewhere.
- **Study notes:** Since both users already use shells present here, denial outputs in `chsh1/chsh2` are testing access control rather than invalid-shell rejection.

