# Research: sources/base-system/shadow/tests/chage/28_chage_interactive_date_EPOCH/config/etc/login.defs

Source group: `group-004630-166c80279ca4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Static `/etc/group` fixture for the `chage` interactive EPOCH test environment.
- **Important symbols/config**: Standard system groups plus `foo:x:1000:`; no member lists are populated.
- **Dependencies**: Paired with [`passwd`] user primary GIDs and [`gshadow`] secure group metadata.
- **Integration role**: Provides baseline NSS-style group database so account tools run in a realistic rootfs-like config tree.
- **Risks**: `passwd` users `myuser1..7` use GID `424242`, but this GID is not defined here; tools that require strict UID/GID consistency could fail or behave differently.
- **Study notes**: This file appears mostly scaffolding; likely not the direct test target for date parsing.

### `config/etc/gshadow`
- **Purpose**: Secure group-shadow companion for the test fixture.
- **Important symbols/config**: Most entries are locked (`*`), while `crontab` and `Debian-exim` use `x`; `foo` exists.
- **Dependencies**: Must align with `/etc/group` group names for tools that validate both files.
- **Integration role**: Ensures group-management code paths have expected files present even if `chage` itself primarily touches user aging.
- **Risks**: Any name mismatch with `/etc/group` can trigger parser/consistency errors in stricter utilities.
- **Study notes**: No admin/member assignments, reinforcing that group relationships are not central in this case.

### `config/etc/login.defs`
- **Purpose**: Global shadow-suite defaults loaded by account-management tools in the fixture.
- **Important symbols/config**:  
  - Aging defaults: `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`  
  - ID ranges: `UID_MIN 1000`, `GID_MIN 100`  
  - Auth/session behavior: `LOGIN_RETRIES 5`, `LOGIN_TIMEOUT 60`, `USERGROUPS_ENAB yes`, paths, tty perms.
- **Dependencies**: Consumed by shadow utilities (`chage`, `useradd`, etc.) as fallback/default policy.
- **Integration role**: Provides deterministic defaults so interactive `chage` behavior is reproducible when fields are omitted or reset.
- **Risks**: Large legacy file includes many PAM-obsoleted knobs; tests can drift if parser behavior changes across shadow versions.
- **Study notes**: For EPOCH-focused testing, the aging defaults are the most relevant lines; the rest mostly simulate realistic distro config.

### `config/etc/passwd`
- **Purpose**: User identity fixture used by `chage` to locate accounts and metadata.
- **Important symbols/config**:  
  - System accounts plus test users `myuser1..myuser7`.  
  - Test users have high UIDs (`424242+`) and shared primary GID `424242`.  
  - Shells mostly `/bin/bash` for test users.
- **Dependencies**: Must match `/etc/shadow` usernames; references group IDs expected in `/etc/group`.
- **Integration role**: Supplies account namespace targeted by interactive `chage` operations.
- **Risks**: Missing group definition for GID `424242` can expose edge behavior in tools that resolve primary group names.
- **Study notes**: The numbered `myuser*` pattern maps directly to varied shadow-aging scenarios.

### `config/etc/shadow`
- **Purpose**: Core aging/expiry test matrix for interactive `chage` date handling (including epoch semantics).
- **Important symbols/config**:  
  - Shadow field structure: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.  
  - `lastchg` values like `12991/12992` are days-since-epoch style values.  
  - Users intentionally vary edge fields:  
    - `myuser2` custom min/max/warn (`1:99996:5`)  
    - `myuser3` `expire=0`  
    - `myuser4` `expire=1`  
    - `myuser5` `inactive=0`  
    - `myuser6/myuser7` `inactive=1`
- **Dependencies**: Bound to `/etc/passwd` usernames; `chage` reads/writes this file directly.
- **Integration role**: Primary assertion surface for the test; interactive date input should transform into correct day-count fields.
- **Risks**: `0` and `1` in `inactive/expire` are classic boundary values and can be misinterpreted as “unset”, “epoch”, or “immediate” depending on implementation.
- **Study notes**: This is the key file to diff before/after test execution to confirm EPOCH parsing behavior.

