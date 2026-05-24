# Research: sources/base-system/shadow/tests/failures/newusers/01_newusers_open_passwd_failure/config/etc/login.defs

Source group: `group-005372-7ede6d193d3d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Static group database fixture for the `newusers` failure test (`01_newusers_open_passwd_failure`), representing a Debian-like baseline `/etc/group`.
- **Important symbols/config**: Standard system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) with fixed GIDs; no explicit member lists (empty 4th field) in this snapshot.
- **Dependencies**: Must stay consistent with `/etc/gshadow` (same group names) and with `/etc/passwd` primary GIDs.
- **Integration role**: Provides group-resolution context while `newusers` test logic targets passwd-file open failure; ensures failures are isolated from missing group metadata.
- **Risks**: Drift against `gshadow` or passwd GID references can create secondary failures unrelated to the intended passwd-open error path.
- **Study notes**: Validate one-to-one name mapping with `gshadow`; check that any new test users/groups added elsewhere preserve deterministic GID behavior.

### `config/etc/gshadow`
- **Purpose**: Shadowed group-security fixture paired with `/etc/group` for the same failure scenario.
- **Important symbols/config**: Most entries use `*` (locked/no group password); `crontab` and `Debian-exim` use `x`, indicating password field indirection semantics in this fixture set.
- **Dependencies**: Tight coupling to `/etc/group` entry names/order expectations in tooling.
- **Integration role**: Ensures group-shadow layer is present so `newusers` execution path does not fail early due to missing/invalid gshadow setup.
- **Risks**: Name mismatch with `/etc/group` can trigger integrity checks and mask the target passwd-open failure.
- **Study notes**: In tests focusing passwd I/O errors, keep gshadow “boring” and valid to avoid confounding failure causes.

### `config/etc/login.defs`
- **Purpose**: Behavior/config fixture for shadow utilities (`newusers`, `useradd`, login stack defaults) used during test execution.
- **Important symbols/config**:  
  - Identity ranges: `UID_MIN 1000`, `GID_MIN 100`  
  - Password aging: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`  
  - Paths: `ENV_SUPATH`, `ENV_PATH`, `MAIL_DIR`  
  - Operational toggles: `USERGROUPS_ENAB yes`, `DEFAULT_HOME yes`, logging flags.
- **Dependencies**: Consumed by shadow tools; interacts conceptually with PAM policy but many legacy fields are marked obsolete.
- **Integration role**: Supplies deterministic defaults so `newusers` parsing/account creation logic runs with known policy inputs before hitting the intended passwd-open failure.
- **Risks**: Changing UID/GID bounds or account policy can alter side effects and make failure reproduction non-comparable across environments.
- **Study notes**: For this specific failure class, treat `login.defs` as baseline control-plane config, not the fault injection point.

### `config/etc/passwd`
- **Purpose**: Primary account database fixture; central file in this test because scenario name indicates failure opening passwd.
- **Important symbols/config**: Minimal system/service accounts with classic fields (`name:x:uid:gid:gecos:home:shell`); includes `root`, service users, `nobody`, `Debian-exim`.
- **Dependencies**: UID/GID links to `/etc/group`; password placeholders delegate real hashes/locks to `/etc/shadow`.
- **Integration role**: Target resource for `newusers` read/modify workflow; test likely injects inability to open/write this file while surrounding account data stays valid.
- **Risks**: Any format corruption here can cause parser errors instead of open-failure behavior; missing referenced GIDs can produce unrelated validation failures.
- **Study notes**: In this test family, distinguish **file accessibility failure** from **content/semantic failure** when triaging outcomes.

### `config/etc/shadow`
- **Purpose**: Secure password-aging fixture paired with `/etc/passwd`.
- **Important symbols/config**:  
  - `root` has a hashed password (`$1$...`, MD5-crypt style).  
  - Most system users are locked with `*`; `Debian-exim` uses `!` (locked).  
  - Aging fields align with long-lived system-account defaults.
- **Dependencies**: Entry names must match `/etc/passwd`; semantics influenced by `login.defs` defaults.
- **Integration role**: Maintains valid auth backend state so `newusers` test can focus on passwd-file open failure path.
- **Risks**: Name mismatch or malformed aging fields can trigger shadow consistency failures and obscure intended test signal.
- **Study notes**: Verify passwd/shadow row parity first when debugging; then inspect I/O permission/path setup for the actual open-failure trigger.

