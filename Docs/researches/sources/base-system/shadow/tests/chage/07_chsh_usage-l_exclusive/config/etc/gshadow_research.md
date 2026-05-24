# Research: sources/base-system/shadow/tests/chage/07_chsh_usage-l_exclusive/config/etc/gshadow

Source group: `group-004567-6050cd47f534`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chage/07_chsh_usage-l_exclusive/config/etc/group`
- **Purpose**: Static `/etc/group` fixture for a shadow test environment, providing deterministic group database state.
- **Important symbols/config**: Standard low GID system groups (`root`, `daemon`, `sudo`, etc.) plus custom `myuser:x:424242:` for test users.
- **Dependencies**: Must align with `/etc/passwd` primary GIDs and `/etc/gshadow` group names.
- **Integration role**: Supplies group resolution context when test binaries read local account/group files instead of host system data.
- **Risks/edge cases**: `myuser` has no explicit member list; tests must rely on primary GID mapping from passwd, not supplementary group membership.
- **Study notes**: Good fixture for validating behavior with mixed system/user ranges and a high custom GID.

### FILE: `sources/base-system/shadow/tests/chage/07_chsh_usage-l_exclusive/config/etc/gshadow`
- **Purpose**: Shadow-group counterpart to `group`, defining secure group metadata.
- **Important symbols/config**: Nearly all entries use `*` (locked/no usable group password); `crontab`, `Debian-exim`, `myuser` use `x`; no admins/members listed.
- **Dependencies**: Requires one-to-one name alignment with `/etc/group`; tools parsing shadow group data depend on this schema.
- **Integration role**: Ensures test runs exercise code paths that read `gshadow` without depending on host secrets or memberships.
- **Risks/edge cases**: Mixed `*` and `x` password markers may trigger different parser branches in strict implementations.
- **Study notes**: Fixture emphasizes parsing validity and locked-group behavior rather than membership logic.

### FILE: `sources/base-system/shadow/tests/chage/07_chsh_usage-l_exclusive/config/etc/passwd`
- **Purpose**: User/account fixture with system accounts plus a controlled set of custom users.
- **Important symbols/config**:  
  - Custom users `myuser1..myuser7` with UIDs `424242..424248`, all primary GID `424242`.  
  - Shell diversity: system users mostly `/bin/sh`, `Debian-exim` uses `/bin/false`, custom users use `/bin/bash`.  
  - `nobody`/`nogroup` style unprivileged account present.
- **Dependencies**: Primary GIDs must exist in `/etc/group`; usernames must match `/etc/shadow`.
- **Integration role**: Drives account lookup and shell-related behavior under test while avoiding real machine accounts.
- **Risks/edge cases**: `/home` is shared for all custom users in this fixture; fine for parser tests, but not realistic for runtime/home-dir semantics.
- **Study notes**: Dataset is intentionally broad enough to cover system/service/user account classes in one fixture.

### FILE: `sources/base-system/shadow/tests/chage/07_chsh_usage-l_exclusive/config/etc/shadow`
- **Purpose**: Password-aging/authentication fixture paired with `passwd`, enabling tests across multiple aging states.
- **Important symbols/config**:  
  - Locked service accounts (`*`, `!`) and hashed user passwords (MD5-style `$1$...`).  
  - Custom users vary aging fields (`min`, `max`, `warn`, `inactive`, `expire`) to represent distinct policy states.  
  - Examples include explicit `expire` values (`0`, `1`) and explicit `inactive` values (`0`, `1`).
- **Dependencies**: Username parity with `/etc/passwd`; field semantics interpreted by shadow utilities (`chage`, auth/account checks).
- **Integration role**: Core input for validating shadow-field parsing and policy handling in controlled test runs.
- **Risks/edge cases**: Uses old hash format and synthetic day counts; suitable for fixture stability, not security realism.
- **Study notes**: The `myuser1..7` matrix is the key part to inspect when tracing logic tied to password aging and expiry transitions.

