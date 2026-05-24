# Research: sources/base-system/shadow/tests/usertools/01/04_useradd_specified_UID/gshadow

Source group: `group-007278-7918e59ee3a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## Work Item `group-007278-7918e59ee3a5`

### FILE: `sources/base-system/shadow/tests/usertools/01/04_useradd_specified_UID/group`
- **Purpose:** Fixture for expected `/etc/group` state in a `useradd` test where a user is created with a specified UID.
- **Important symbols/config:** Standard `group` format `name:passwd:GID:members`; notable test row is `test1:x:4242:` (primary group with GID 4242).
- **Dependencies:** Must stay consistent with `passwd`/`gshadow` fixtures and `useradd` defaults (whether a per-user group is auto-created).
- **Integration role:** Baseline file consumed by test harness to validate group DB output after running the test scenario.
- **Risks:**  
  - Assumes exact group set/order (Debian-like baseline groups included).  
  - GID/username mismatch with other fixtures will cause false failures.
- **Study notes:** `test1` appears as a standalone group with no members, matching common user-private-group behavior.

### FILE: `sources/base-system/shadow/tests/usertools/01/04_useradd_specified_UID/gshadow`
- **Purpose:** Secure group metadata companion to `group` fixture.
- **Important symbols/config:** `gshadow` format `name:passwd:admins:members`; `test1:!::` indicates locked/disabled group password.
- **Dependencies:** Group names and ordering should align with `group`; parser behavior depends on shadow-utils semantics for `*`, `!`, `x`.
- **Integration role:** Verifies `useradd` path keeps `gshadow` in sync when creating user/group records.
- **Risks:** Marker interpretation differences (`*` vs `!` vs `x`) can be implementation-sensitive; desync with `group` file is a common regression.
- **Study notes:** Presence of mixed markers (`*`, `x`, `!`) suggests fixture is intentionally close to real distro data, not fully normalized.

### FILE: `sources/base-system/shadow/tests/usertools/01/04_useradd_specified_UID/passwd`
- **Purpose:** Expected `/etc/passwd` fixture for the specified-UID user creation case.
- **Important symbols/config:** `passwd` format `name:passwd:UID:GID:GECOS:home:shell`; `test1:x:4242:4242::/home/test1:/bin/sh` is the key assertion.
- **Dependencies:** `UID/GID` must match `group` entry; account defaults (home dir, shell) come from `useradd` config/environment.
- **Integration role:** Confirms `useradd -u` sets explicit UID and coherent primary GID/account fields.
- **Risks:**  
  - Default shell/home differences across environments can break strict fixture comparisons.  
  - Reliance on fixed legacy accounts may reduce portability.
- **Study notes:** Test validates both UID assignment and user-private-group linkage via identical `4242` UID/GID.

### FILE: `sources/base-system/shadow/tests/usertools/01/04_useradd_specified_UID/shadow`
- **Purpose:** Expected `/etc/shadow` fixture after user creation.
- **Important symbols/config:** `shadow` format `name:hash:lastchg:min:max:warn:inactive:expire:reserved`; `test1:!:@TODAY@:0:99999:7:::` uses a date placeholder token.
- **Dependencies:** Harness must substitute `@TODAY@` deterministically; must align with `passwd` user list.
- **Integration role:** Validates password-lock state for new account plus password-aging defaults with current-day stamp.
- **Risks:**  
  - Date token handling is fragile (timezone/day rollover issues if computed inconsistently).  
  - Lock marker `!` behavior may vary if account initialization policy changes.
- **Study notes:** `@TODAY@` is the key dynamic field; all other aging values are static defaults in this fixture.

