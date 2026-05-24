# Research: sources/base-system/shadow/tests/chroot/useradd/02_useradd--root_login.defs/data/gshadow

Source group: `group-004753-ea9bb9dbec60`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chroot/useradd/02_useradd--root_login.defs/data/group`
- **Purpose**: Static `/etc/group` fixture for a chrooted `useradd` test (`--root`, `login.defs` scenario), providing pre-existing group namespace and GID collisions.
- **Important symbols/config**:
  - Core system groups (`root`, `daemon`, `sudo`, `users`, `nogroup`) with expected low/system GIDs.
  - Preseeded custom groups: `myuser:x:424242:` and `foo:x:2000:` likely used to test behavior when user/group IDs already exist.
- **Dependencies**:
  - Must stay consistent with `passwd` primary GIDs and `gshadow` group names.
- **Integration role**:
  - Baseline identity DB state consumed by shadow tools in test chroot before `useradd` execution.
- **Risks**:
  - Any drift vs `passwd`/`gshadow` (missing group, mismatched GID) can produce misleading test failures unrelated to target logic.
- **Study notes**:
  - High-value cases are `myuser` and `foo`, which appear across all account files and likely anchor expected assertions.

### FILE: `sources/base-system/shadow/tests/chroot/useradd/02_useradd--root_login.defs/data/gshadow`
- **Purpose**: Companion `/etc/gshadow` fixture for secure group metadata in the same chroot test.
- **Important symbols/config**:
  - Most entries use `*` (locked/unusable group password).
  - `crontab`, `Debian-exim`, `myuser` use `x`; `foo` uses `!` (explicitly locked), giving varied lock-state coverage.
- **Dependencies**:
  - Group names must map 1:1 with `group`; semantics depend on shadow/group parsers in shadow suite.
- **Integration role**:
  - Ensures group security metadata exists so `useradd`/related helpers run in a realistic shadow-enabled environment.
- **Risks**:
  - Unexpected password-marker semantics (`*` vs `!` vs `x`) can change behavior across platforms/build configs.
- **Study notes**:
  - `foo:!::` is likely intentional to validate behavior around locked group credentials.

### FILE: `sources/base-system/shadow/tests/chroot/useradd/02_useradd--root_login.defs/data/passwd`
- **Purpose**: `/etc/passwd` fixture defining users visible before the tested `useradd` run.
- **Important symbols/config**:
  - Standard system accounts plus targeted fixtures:
    - `myuser:x:424242:424242::/home/:/bin/sh`
    - `foo:x:2000:2000::/home/foo:`
    - `testsuite::424243:424243::/home:/bin/bash` (empty passwd field).
  - Root shell is `/bin/bash`; several service accounts use `/bin/sh` or `/bin/false`.
- **Dependencies**:
  - Username/GID relationships must match `group`.
  - Password handling must align with `shadow` (shadowed auth model).
- **Integration role**:
  - Drives account-existence, UID/GID allocation, shell/home defaults, and conflict scenarios for `useradd`.
- **Risks**:
  - Empty passwd field (`testsuite`) and trailing empty shell for `foo` can trigger edge-path parsing differences.
- **Study notes**:
  - Existing high UID/GID entries suggest tests around non-default ID ranges or collision handling.

### FILE: `sources/base-system/shadow/tests/chroot/useradd/02_useradd--root_login.defs/data/shadow`
- **Purpose**: `/etc/shadow` fixture with password hashes, lock states, and aging fields for the same users.
- **Important symbols/config**:
  - Real hash values for `root` and `myuser`; many service users `*` (disabled), `Debian-exim`/`foo` use `!` (locked).
  - `foo:!:@TODAY@:0:99999:7:::` includes `@TODAY@` placeholder, likely substituted at test runtime for deterministic aging date.
- **Dependencies**:
  - Usernames must match `passwd`.
  - Date/aging semantics depend on test harness substitution and shadow utilities’ date parsing.
- **Integration role**:
  - Enables validation of password/aging side effects from `useradd` under chroot + `login.defs` inputs.
- **Risks**:
  - If `@TODAY@` substitution fails, tests may fail due to invalid shadow format rather than business logic.
  - Hash algorithm assumptions (`$1$` MD5-style) may be sensitive in hardened builds.
- **Study notes**:
  - Focus on lock marker transitions and date field generation for newly created or modified accounts.

