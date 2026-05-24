# Research: sources/base-system/shadow/tests/usertools/useradd/24_useradd_usage-s_invalid2/config/etc/gshadow

Source group: `group-007790-75c358f8d44f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/24_useradd_usage-s_invalid2/config/etc/group`
- **Purpose**: Static group database fixture for a `shadow` `useradd` test case (`usage-s_invalid2`), providing known pre-test group state.
- **Important symbols/config**: Standard `/etc/group` format `name:passwd:GID:members`; includes core system groups (`root`, `daemon`, `shadow`, `sudo`, `users`, `nogroup`) plus `crontab` (GID 101) and `Debian-exim` (GID 102).
- **Dependencies**: Consumed with matching `passwd`/`gshadow` fixtures by shadow-utils test harness; relies on canonical GID mapping consistency.
- **Integration role**: Baseline for validating that `useradd` option-parsing failure (invalid `-s` usage) does not incorrectly alter group records.
- **Risks**: Test brittleness if UID/GID conventions differ across distro expectations; mismatch risk if companion files are edited without synchronized updates.
- **Study notes**: Check cross-file invariants for `Debian-exim`, `nogroup`, and shared GIDs before/after test execution.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/24_useradd_usage-s_invalid2/config/etc/gshadow`
- **Purpose**: Secure group shadow fixture paired with `/etc/group` for the same test scenario.
- **Important symbols/config**: `/etc/gshadow` format `name:passwd:admins:members`; mostly `*` locked passwords, but `crontab` and `Debian-exim` use `x` placeholder.
- **Dependencies**: Must stay 1:1 with group names in `group`; interpreted by group-management/shadow tools during test execution.
- **Integration role**: Ensures test environment reflects realistic dual-file group state so `useradd` behavior is checked under normal shadow-enabled conditions.
- **Risks**: Any missing/extra group line relative to `group` can cause failures unrelated to `-s` validation intent.
- **Study notes**: Verify that no admins/members are set (empty fields), reinforcing this is a clean baseline fixture.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/24_useradd_usage-s_invalid2/config/etc/passwd`
- **Purpose**: User account fixture defining pre-existing accounts for `useradd` negative-usage testing.
- **Important symbols/config**: `/etc/passwd` format `user:x:UID:GID:GECOS:home:shell`; includes typical system users and `Debian-exim` with `/bin/false`; `nobody` at UID/GID 65534.
- **Dependencies**: UID/GID entries depend on `group`; username set depends on `shadow` for password/aging fields.
- **Integration role**: Provides deterministic account namespace so invalid `useradd -s` invocation can be tested against a populated, realistic passwd database.
- **Risks**: Inconsistent UID/GID or missing group entries can mask true parser/usage errors with setup errors.
- **Study notes**: Root uses `/bin/bash` while most system users use `/bin/sh`; useful when comparing shell-related validation effects.

### FILE: `sources/base-system/shadow/tests/usertools/useradd/24_useradd_usage-s_invalid2/config/etc/shadow`
- **Purpose**: Password/aging fixture backing `passwd` entries for the test.
- **Important symbols/config**: `/etc/shadow` format `user:hash:lastchg:min:max:warn:inactive:expire:reserved`; root has an MD5-style hash (`$1$...`), most system users are locked (`*`), `Debian-exim` is locked with `!`.
- **Dependencies**: Must align exactly with usernames in `passwd`; parsed by shadow-utils auth/account code paths used by `useradd`.
- **Integration role**: Completes realistic account state, ensuring `useradd` invalid-option test runs in a full shadow-enabled environment.
- **Risks**: Real-looking hash material in fixtures may trigger policy concerns; aging field drift can cause non-target behavior in stricter environments.
- **Study notes**: Primary invariant is username parity with `passwd`; differences between `*` and `!` lock semantics may matter in adjacent tests.

