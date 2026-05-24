# Research: sources/base-system/shadow/tests/chage/34_chage_interactive-W_invalid2/config/etc/login.defs

Source group: `group-004643-6ffe4d208dcc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chage/34_chage_interactive-W_invalid2/config/etc/group`

- **Purpose**: Baseline group database for this `chage` test fixture; provides stable GID/name mapping for accounts referenced in `passwd`.
- **Important symbols/config**: Standard system groups (`root`, `daemon`, `tty`, etc.), `users:x:100`, `nogroup:x:65534`, service groups (`crontab`, `Debian-exim`), and custom `foo:x:1000`.
- **Dependencies**: Must align with `passwd` primary GIDs (e.g., `myuser*` use GID `424242`, which is **not** present here).
- **Integration role**: Supports account resolution and environment realism while testing `chage` behavior; group completeness is secondary to password-aging logic.
- **Risks**: Missing group `424242` can create non-critical inconsistency if any test step validates group existence strictly.
- **Study notes**: This file is mostly scaffolding; focus more on `shadow` aging fields for `chage` logic.

### FILE: `sources/base-system/shadow/tests/chage/34_chage_interactive-W_invalid2/config/etc/gshadow`

- **Purpose**: Shadow-group companion for `group`; defines protected group entries.
- **Important symbols/config**: Most entries are locked (`*`), some use `x` (`crontab`, `Debian-exim`), no explicit admins/members populated.
- **Dependencies**: Mirrors names in `group`; parser-level consistency check target rather than behavioral driver for `chage`.
- **Integration role**: Completes `/etc` identity dataset expected by shadow-utils test environments.
- **Risks**: Minor format divergence (`*` vs `x`) may matter only if tests assert exact lock marker semantics.
- **Study notes**: Likely irrelevant to `-W` validation path, but required for realistic account DB state.

### FILE: `sources/base-system/shadow/tests/chage/34_chage_interactive-W_invalid2/config/etc/login.defs`

- **Purpose**: Global defaults consumed by shadow tools; provides fallback aging/policy parameters.
- **Important symbols/config**:  
  - Password aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`  
  - UID/GID allocation ranges: `UID_MIN 1000`, `GID_MIN 100`  
  - Misc auth/session knobs (`LOGIN_RETRIES`, `LOGIN_TIMEOUT`, `SYSLOG_SU_ENAB`, etc.)
- **Dependencies**: Read by shadow utilities including `chage`; effective values may be overridden by explicit `shadow` fields.
- **Integration role**: Establishes deterministic defaults so interactive `chage` tests can isolate invalid `-W` handling.
- **Risks**: Many options are PAM-obsoleted; if test harness/environment differs, some settings may be ignored.
- **Study notes**: For this case, prioritize relation between `PASS_WARN_AGE` default and per-user warn field edits in `shadow`.

### FILE: `sources/base-system/shadow/tests/chage/34_chage_interactive-W_invalid2/config/etc/passwd`

- **Purpose**: Account identity map for test users and system users.
- **Important symbols/config**:  
  - Test principals: `myuser1`..`myuser7` with UIDs `424242`..`424248`  
  - Shared primary GID `424242` for all `myuser*`  
  - Login shells mostly `/bin/bash` for test users
- **Dependencies**: Must pair with `shadow` entries of same usernames; GID link expected in `group` (but missing here).
- **Integration role**: Provides target accounts that `chage` interactive flow modifies/queries.
- **Risks**: Nonexistent primary group `424242` may be tolerated but can break stricter identity validation in some environments.
- **Study notes**: `passwd` itself does not carry aging data; all `-W`/aging assertions should trace to `shadow`.

### FILE: `sources/base-system/shadow/tests/chage/34_chage_interactive-W_invalid2/config/etc/shadow`

- **Purpose**: Core aging-policy dataset for `chage` test `34_chage_interactive-W_invalid2`; this is the main behavioral input.
- **Important symbols/config**: Shadow field layout is `login:pass:lastchg:min:max:warn:inactive:expire:flag`.
  - `myuser1`: baseline (`warn=7`, empty inactive/expire/flag)
  - `myuser2`: non-default aging (`min=1`, `max=99996`, `warn=5`)
  - `myuser3`: `expire=0`
  - `myuser4`: `expire=1`
  - `myuser5`: `inactive=0`
  - `myuser6`, `myuser7`: `inactive=1`
- **Dependencies**: Tied to `passwd` usernames; defaults from `login.defs` are fallback only.
- **Integration role**: Encodes edge values (0/1/empty) likely used to verify interactive `chage -W` invalid input handling without conflating other fields.
- **Risks**: Uses old MD5-style hashes (`$1$...`), acceptable for test fixtures but insecure outside tests; `expire`/`inactive` boundary values can be parser-sensitive.
- **Study notes**: Compare how interactive invalid `-W` attempts preserve or mutate existing `warn` across users with different `inactive/expire` states.

