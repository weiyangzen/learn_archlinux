# Research: sources/base-system/shadow/tests/chage/30_chage_interactive_date_pre-EPOCH2/config/etc/login.defs

Source group: `group-004635-fabb9e7c4a5b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chage/30_chage_interactive_date_pre-EPOCH2/config/etc/group`

- **Purpose**: Group database fixture for the `chage` interactive date test environment.
- **Important symbols/config**: Standard Debian-like system groups plus `foo:x:1000:`; no explicit member lists on any line.
- **Dependencies**: Must align with `passwd` GIDs and `gshadow` group names.
- **Integration role**: Provides `/etc/group` content consumed by shadow tools during the test run.
- **Risks**: `passwd` test users use primary GID `424242`, which is not defined here; this mismatch may be intentional but can affect tools that validate group existence.
- **Study notes**: This file is mostly baseline scaffolding; the test’s date behavior is likely driven elsewhere (`shadow`), not by group membership.

### FILE: `sources/base-system/shadow/tests/chage/30_chage_interactive_date_pre-EPOCH2/config/etc/gshadow`

- **Purpose**: Secure group database companion to `/etc/group` for the same fixture.
- **Important symbols/config**: Nearly 1:1 name coverage with `group`; most entries are locked (`*`), while `crontab` and `Debian-exim` use `x`.
- **Dependencies**: Must stay synchronized with `/etc/group` names for consistent NSS/shadow behavior.
- **Integration role**: Ensures shadow-aware group operations see a complete gshadow file during tests.
- **Risks**: Drift between `group` and `gshadow` would create ambiguous behavior; this fixture currently appears aligned by names.
- **Study notes**: No administrative/member lists are populated, keeping focus away from group-management edge cases.

### FILE: `sources/base-system/shadow/tests/chage/30_chage_interactive_date_pre-EPOCH2/config/etc/login.defs`

- **Purpose**: Global shadow/login policy baseline in the fixture chroot.
- **Important symbols/config**:  
  - `PASS_MAX_DAYS 99999`, `PASS_MIN_DAYS 0`, `PASS_WARN_AGE 7`  
  - `UID_MIN 1000`, `GID_MIN 100`  
  - `DEFAULT_HOME yes`, `USERGROUPS_ENAB yes`  
  - Logging and path defaults (`FAILLOG_ENAB`, `ENV_PATH`, `ENV_SUPATH`, etc.).
- **Dependencies**: Read by shadow utilities (`useradd`, `login` family, sometimes `chage`-adjacent flows) as defaults/fallback policy.
- **Integration role**: Establishes deterministic defaults so per-user shadow fields can be tested without host-policy leakage.
- **Risks**: Many settings are PAM-obsoleted; behavior can differ if test harness or build toggles PAM interactions.
- **Study notes**: For this specific `chage` scenario, per-user `/etc/shadow` fields are likely the decisive inputs; `login.defs` is mainly environmental stability.

### FILE: `sources/base-system/shadow/tests/chage/30_chage_interactive_date_pre-EPOCH2/config/etc/passwd`

- **Purpose**: User account fixture defining identities/shells/home paths for `chage` testing.
- **Important symbols/config**:  
  - System users plus `myuser1`…`myuser7` with UIDs `424242`–`424248`.  
  - All custom users share primary GID `424242` and shell `/bin/bash`.
- **Dependencies**: Must pair with `/etc/shadow` for aging data and `/etc/group` for GID resolution.
- **Integration role**: Supplies account records that `chage` targets interactively/non-interactively.
- **Risks**: Shared, undefined GID `424242` (not present in provided `group`) may cause ancillary lookup issues outside strict `chage` field editing.
- **Study notes**: Multiple near-identical users are deliberate test vectors for varying shadow aging states.

### FILE: `sources/base-system/shadow/tests/chage/30_chage_interactive_date_pre-EPOCH2/config/etc/shadow`

- **Purpose**: Core aging-policy fixture for the `30_chage_interactive_date_pre-EPOCH2` test.
- **Important symbols/config**:  
  - Custom users have controlled differences in fields 3–8 (`lastchg:min:max:warn:inactive:expire:flag`).  
  - `myuser4` has `expire=1`, `myuser3` has `expire=0`; `myuser5/6/7` vary `inactive` (`0` vs `1`) with empty/filled `expire`.
  - `myuser2` uses non-default `min/max/warn` (`1/99996/5`) for contrast.
- **Dependencies**: Consumed directly by `chage`; mapped by username from `/etc/passwd`.
- **Integration role**: Encodes boundary conditions around epoch-adjacent day values used in interactive date handling.
- **Risks**: Uses legacy MD5 crypt (`$1$`) and repeated hashes (fine for fixture, insecure otherwise). Misreading field positions could invalidate interpretation of inactive vs expire behavior.
- **Study notes**: This is the primary evidence file for pre-/near-epoch date edge cases; interpret numeric fields as day counts from Unix epoch when analyzing expected `chage` outcomes.

