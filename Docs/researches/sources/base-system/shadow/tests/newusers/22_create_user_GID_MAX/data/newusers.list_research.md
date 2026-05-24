# Research: sources/base-system/shadow/tests/newusers/22_create_user_GID_MAX/data/newusers.list

Source group: `group-006685-460f33f6a912`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newusers/22_create_user_GID_MAX/data/group`
- **Purpose:** Group database fixture/template for a `newusers` test around high GID handling (`22_create_user_GID_MAX`).
- **Important symbols/configuration:**  
  - `foo1:x:60000:` (high numeric GID)  
  - `foo2:x:1000:` (normal-range GID)  
  - Many standard system groups to emulate a realistic `/etc/group`.
- **Dependencies:** Must stay consistent with [`gshadow`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/22_create_user_GID_MAX/data/gshadow) and user primary GIDs in [`passwd`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/22_create_user_GID_MAX/data/passwd).
- **Integration role:** Provides group-name/GID resolution targets used when processing entries from `newusers.list`.
- **Risks:** Desync with `gshadow` or `passwd` can cause false failures; high-ID edge cases are sensitive to global UID/GID policy settings.
- **Study notes:** Focus on `foo1`/`foo2` mappings, not the long system-group prelude.

### FILE: `sources/base-system/shadow/tests/newusers/22_create_user_GID_MAX/data/gshadow`
- **Purpose:** Secure group shadow companion fixture for the same test.
- **Important symbols/configuration:**  
  - Entries mirror `group` names one-to-one.  
  - Mostly `*` (locked/no group password), with a few `x` entries.
- **Dependencies:** Structural parity with [`group`](#/home/sansha/Github/learn_archlinux/sources/base-system/shadow/tests/newusers/22_create_user_GID_MAX/data/group) is required.
- **Integration role:** Validates that group-shadow state remains coherent when `newusers` logic touches account/group metadata.
- **Risks:** Missing or reordered entries versus `group` can break test assumptions unrelated to the target behavior.
- **Study notes:** Treat as integrity scaffolding; this file mainly guards consistency.

### FILE: `sources/base-system/shadow/tests/newusers/22_create_user_GID_MAX/data/newusers.list`
- **Purpose:** Direct input payload to `newusers`.
- **Important symbols/configuration:**  
  - Format: `login:passwd:uid:gid:gecos:home:shell`.  
  - `foo1:...::60000:...` leaves UID empty, forces primary GID `60000`.  
  - `foo2:...:60000::...` sets UID `60000`, leaves primary GID empty.
- **Dependencies:** Resolution depends on existing group entries (`foo1`, `foo2`) and allocator/default logic in `newusers`.
- **Integration role:** Core driver for this edge-case scenario (mixed explicit UID/GID near high numeric boundaries).
- **Risks:** Empty-field semantics are positional and easy to misread; one colon shift changes test intent.
- **Study notes:** This is the most important file for intent; read it first when debugging the case.

### FILE: `sources/base-system/shadow/tests/newusers/22_create_user_GID_MAX/data/passwd`
- **Purpose:** Expected `/etc/passwd`-style state for the scenario.
- **Important symbols/configuration:**  
  - `foo1:x:1000:60000:...` (allocated UID, high primary GID).  
  - `foo2:x:60000:1000:...` (explicit high UID, resolved primary GID from existing group).
- **Dependencies:** Must align with `group` GIDs and `newusers.list` field choices.
- **Integration role:** Verifies account record generation/mapping behavior after applying `newusers` input.
- **Risks:** If allocator policy or min/max ID config differs, expected IDs can drift and fail.
- **Study notes:** The `foo1`/`foo2` cross-pattern demonstrates independent UID/GID handling paths.

### FILE: `sources/base-system/shadow/tests/newusers/22_create_user_GID_MAX/data/shadow`
- **Purpose:** Expected `/etc/shadow`-style state for created/updated users.
- **Important symbols/configuration:**  
  - `foo1:@PASS_DES foo1Pass@:@TODAY@:...`  
  - `foo2:@PASS_DES foo2Pass@:@TODAY@:...`  
  - `@PASS_DES ...@` and `@TODAY@` are substitution tokens (hash/date normalization in test harness).
- **Dependencies:** Tied to password-processing backend and test-time macro expansion.
- **Integration role:** Confirms password field generation and aging baseline for the new users.
- **Risks:** Crypto backend or date handling changes can break expectations even when UID/GID logic is correct.
- **Study notes:** Validate token expansion rules before assuming auth logic regressions.

