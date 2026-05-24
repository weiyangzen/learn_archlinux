# Research: sources/base-system/shadow/tests/usertools/userdel/05_userdel_no_USERGROUPS_ENAB/data/gshadow

Source group: `group-007996-f7c14dea6737`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/05_userdel_no_USERGROUPS_ENAB/data/group`

- **Purpose**: Canonical `group` fixture for a `userdel` test case where `USERGROUPS_ENAB` is disabled (per directory name).
- **Important symbols/configuration**:  
  - Standard `/etc/group` schema: `name:passwd_placeholder:GID:members`.  
  - Custom test groups: `foo:x:1000:` and `foo2:x:1001:`.  
  - Presence of `foo` group without matching `foo` user in `passwd` suggests the tested behavior is “do not auto-remove user-private group when USERGROUPS_ENAB is off.”
- **Dependencies**: Must stay consistent with `gshadow` group names/GIDs and with `passwd` primary GIDs (`foo2` user uses GID 1001).
- **Integration role**: Provides expected group-state input/output for the `userdel` test harness.
- **Risks**: If IDs or group names drift from paired fixtures, test may fail for consistency reasons rather than `userdel` logic.
- **Study notes**: Focus on `foo` vs `foo2` as the key differential signal in this scenario.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/05_userdel_no_USERGROUPS_ENAB/data/gshadow`

- **Purpose**: Companion `gshadow` fixture aligned to the `group` file for the same test.
- **Important symbols/configuration**:  
  - Schema: `name:passwd:admins:members`.  
  - Most entries use `*` (locked/no direct group password); some system groups use `x`.  
  - Both `foo` and `foo2` exist, mirroring `group`.
- **Dependencies**: Must mirror `group` entries exactly by group name to satisfy shadow-utils consistency checks.
- **Integration role**: Validates that group-shadow metadata remains coherent after `userdel` behavior under this config.
- **Risks**: Any mismatch with `group` can trigger parser/integrity errors that mask the target behavior.
- **Study notes**: In this test, `gshadow` mainly enforces structural parity, not complex membership logic.

### FILE: `sources/base-system/shadow/tests/usertools/userdel/05_userdel_no_USERGROUPS_ENAB/data/passwd`

- **Purpose**: `passwd` fixture showing remaining users after deletion scenario.
- **Important symbols/configuration**:  
  - Schema: `name:pw:UID:GID:gecos:home:shell`.  
  - `foo2:x:1001:1001:::/bin/false` is present.  
  - `foo` user is absent, while `foo` group still exists in `group`.
- **Dependencies**: Cross-file alignment with `shadow` (same user set) and `group` (valid primary GIDs).
- **Integration role**: Encodes account-level result for `userdel` under disabled user-group auto management.
- **Risks**: Inconsistent UID/GID mappings or missing shadow counterpart can invalidate test semantics.
- **Study notes**: The strongest behavioral cue is “user removed, similarly named group retained.”

### FILE: `sources/base-system/shadow/tests/usertools/userdel/05_userdel_no_USERGROUPS_ENAB/data/shadow`

- **Purpose**: `shadow` fixture corresponding to the `passwd` user set for this test state.
- **Important symbols/configuration**:  
  - Schema: `name:hash:lastchg:min:max:warn:inactive:expire:reserved`.  
  - Service/system accounts mostly `*`; `Debian-exim` and `foo2` use `!` (locked).  
  - `foo2` exists; `foo` does not, matching `passwd`.
- **Dependencies**: Must match `passwd` usernames exactly; aging fields are secondary but syntactically required.
- **Integration role**: Confirms credential-store side effects of `userdel` are applied to users only, while group retention is tested via `group/gshadow`.
- **Risks**: Extra/missing shadow entries can cause false failures unrelated to `USERGROUPS_ENAB` behavior.
- **Study notes**: Treat this as the authentication metadata counterpart to the `passwd` fixture; key check is user-set parity.

