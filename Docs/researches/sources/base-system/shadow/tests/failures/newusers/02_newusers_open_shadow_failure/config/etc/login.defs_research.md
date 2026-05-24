# Research: sources/base-system/shadow/tests/failures/newusers/02_newusers_open_shadow_failure/config/etc/login.defs

Source group: `group-005376-c20b9ad51b44`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/failures/newusers/02_newusers_open_shadow_failure/config/etc/group`
- **Purpose:** Seed `/etc/group` for a failure-path integration test of `newusers` (`open_shadow_failure` scenario).
- **Important symbols/config:** Standard group records `name:x:gid:members`; mostly empty member lists; includes system groups plus `crontab` (101) and `Debian-exim` (102).
- **Dependencies:** Must align with [`passwd`](#file-sourcesbase-systemshadowtestsfailuresnewusers02_newusers_open_shadow_failureconfigetcpasswd) primary GIDs and with [`gshadow`](#file-sourcesbase-systemshadowtestsfailuresnewusers02_newusers_open_shadow_failureconfigetcgshadow) group names.
- **Integration role:** Provides group namespace and GID resolution while `newusers` manipulates account state.
- **Risks:** Cross-file drift (missing/mismatched group names or GIDs) can cause unrelated test failures; distro-specific legacy groups can reduce portability.
- **Study notes:** Verify one-to-one group name coverage in `gshadow` and referenced primary GIDs from `passwd`.

## FILE: `sources/base-system/shadow/tests/failures/newusers/02_newusers_open_shadow_failure/config/etc/gshadow`
- **Purpose:** Seed secure group database (`/etc/gshadow`) companion to `/etc/group`.
- **Important symbols/config:** Format `group:passwd:admins:members`; most entries use `*` (locked/no group password), while `crontab` and `Debian-exim` use `x`.
- **Dependencies:** Names must mirror `/etc/group`; parsing behavior depends on shadow tools handling `*` vs `x`.
- **Integration role:** Enables test coverage for code paths that expect both group and gshadow files to exist and be coherent.
- **Risks:** Inconsistent password markers (`*` vs `x`) may intentionally probe edge behavior but can also obscure root-cause if not documented.
- **Study notes:** Check whether the test expects strict equivalence or only existence/parseability of gshadow records.

## FILE: `sources/base-system/shadow/tests/failures/newusers/02_newusers_open_shadow_failure/config/etc/login.defs`
- **Purpose:** Provide baseline `shadow` policy defaults consumed by account-management tools during test execution.
- **Important symbols/config:**  
  - Account ranges: `UID_MIN 1000`, `UID_MAX 60000`, `GID_MIN 100`, `GID_MAX 60000`  
  - Password aging: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`  
  - Behavior/logging: `FAILLOG_ENAB yes`, `SYSLOG_SU_ENAB yes`, `USERGROUPS_ENAB yes`, `DEFAULT_HOME yes`  
  - Paths: `ENV_SUPATH`, `ENV_PATH`, `MAIL_DIR /var/mail`
- **Dependencies:** Read by `newusers`/`useradd` family; interacts with PAM stack assumptions noted in comments.
- **Integration role:** Stabilizes policy inputs so failure is attributable to shadow-file open path, not missing defaults.
- **Risks:** Large legacy config with many obsolete/PAM-superseded knobs can introduce noise when debugging.
- **Study notes:** For this scenario, UID/GID bounds and password-aging defaults are likely the only materially relevant settings.

## FILE: `sources/base-system/shadow/tests/failures/newusers/02_newusers_open_shadow_failure/config/etc/passwd`
- **Purpose:** Seed `/etc/passwd` user table for test environment.
- **Important symbols/config:** Format `user:x:uid:gid:gecos:home:shell`; contains root and service/system users only; no normal user (`uid >= 1000`).
- **Dependencies:** UIDs/GIDs must map to `/etc/group`; usernames must map to `/etc/shadow`.
- **Integration role:** Supplies non-secret account metadata while secret/password state is separated into shadow file.
- **Risks:** Any missing peer entry in shadow/group can fail early and mask the intended `open_shadow_failure` condition.
- **Study notes:** Confirm complete username parity with shadow (`root`, daemons, `Debian-exim`, etc.) and valid shell/home paths for parser expectations.

## FILE: `sources/base-system/shadow/tests/failures/newusers/02_newusers_open_shadow_failure/config/etc/shadow`
- **Purpose:** Seed `/etc/shadow` password-aging and credential state for the failure test.
- **Important symbols/config:** Format `user:passwd:lastchg:min:max:warn:inactive:expire:flag`; root has an actual hash, most service accounts are locked (`*`), `Debian-exim` is disabled (`!`).
- **Dependencies:** Username set must match `/etc/passwd`; tool behavior depends on ability to open/read/write this file in `newusers`.
- **Integration role:** Central artifact for this scenario: test name indicates failure when opening shadow, so this file is key to triggering/asserting that path.
- **Risks:** Presence of a real-looking root hash can be mistaken for production credential data; permission/ownership simulation likely critical but not visible in file content alone.
- **Study notes:** Different lock markers (`*` vs `!`) are useful for parser/state coverage; validate whether the test asserts specific errno/message on shadow open failure.

