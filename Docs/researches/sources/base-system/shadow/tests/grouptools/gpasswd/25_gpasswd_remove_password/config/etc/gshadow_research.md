# Research: sources/base-system/shadow/tests/grouptools/gpasswd/25_gpasswd_remove_password/config/etc/gshadow

Source group: `group-005835-4011fb17e47b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/25_gpasswd_remove_password/config/etc/group`
- **Purpose**: Baseline `/etc/group` fixture for `gpasswd` test case `25_gpasswd_remove_password`; defines group names, GIDs, optional member lists.
- **Important symbols/config**:
  - Format: `group_name:passwd_field:gid:members`.
  - Most groups use `x` in password field (password stored in `gshadow`).
  - `users:x:100:foo` explicitly models member linkage.
  - `foo:x:1000:` creates a normal non-system group likely used as test actor/target.
- **Dependencies**:
  - Must stay consistent with `/etc/gshadow` entries by group name.
  - GIDs should align with `/etc/passwd` users’ primary GIDs where applicable.
- **Integration role**:
  - Input state consumed by test harness before running `gpasswd` password-removal behavior.
- **Risks**:
  - Any mismatch with `gshadow` can make failures ambiguous (tool logic vs fixture corruption).
  - Duplicate or shifted GIDs would alter expected semantics.
- **Study notes**:
  - Focus on groups with non-default membership (`users`) and test user/group (`foo`) as likely assertion points.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/25_gpasswd_remove_password/config/etc/gshadow`
- **Purpose**: Secure group database fixture paired with `/etc/group`; likely primary file mutated/validated in “remove password” flow.
- **Important symbols/config**:
  - Format: `group_name:encrypted_passwd:admins:members`.
  - Most entries are `*` (no group password usable for login to group).
  - `crontab:x::` and `Debian-exim:x::` are notable exceptions with `x` placeholder.
  - `users:*::foo` mirrors `/etc/group` membership.
- **Dependencies**:
  - Must contain same group set as `/etc/group`.
  - Member/admin fields should remain coherent with `/etc/group` members.
- **Integration role**:
  - Canonical source for group password state that `gpasswd` edits in this test.
- **Risks**:
  - Special values (`*`, `x`, empty) have different meanings; incorrect expectation mapping can cause brittle tests.
  - Inconsistent member lists across `group`/`gshadow` can hide true behavior under reconciliation side effects.
- **Study notes**:
  - For “remove password,” compare pre/post transformation of password field tokens per targeted group.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/25_gpasswd_remove_password/config/etc/passwd`
- **Purpose**: User account fixture to provide identity/GID context during `gpasswd` test execution.
- **Important symbols/config**:
  - Format: `user:passwd:uid:gid:gecos:home:shell`.
  - `foo:x:1000:1000:::/bin/false` is a non-login user likely used for controlled membership scenarios.
  - System users map to many predefined groups/GIDs in `/etc/group`.
- **Dependencies**:
  - Primary GIDs should correspond to existing groups in `/etc/group`.
  - Username references (e.g., `foo`) should match group membership fields.
- **Integration role**:
  - Supports account lookups and permission checks while mutating group password metadata.
- **Risks**:
  - If `foo` or other referenced users are missing/misaligned, test may fail for unrelated NSS/account reasons.
- **Study notes**:
  - Verify whether test invokes `gpasswd` as root or specific user; shell set to `/bin/false` indicates identity-only fixture use.

### FILE: `sources/base-system/shadow/tests/grouptools/gpasswd/25_gpasswd_remove_password/config/etc/shadow`
- **Purpose**: Secure user password fixture, mostly locked/system-style entries; ensures full passwd/shadow environment realism.
- **Important symbols/config**:
  - Format: `user:passwd:lastchg:min:max:warn:inactive:expire:reserved`.
  - `root` has a real hash; many system users use `*`; `Debian-exim` and `foo` use `!` (locked).
- **Dependencies**:
  - Username set must align with `/etc/passwd`.
  - Authentication/lock state may affect command execution context if test switches user.
- **Integration role**:
  - Secondary support fixture; not directly about group password removal, but needed for coherent account database state.
- **Risks**:
  - Unexpected auth assumptions in harness (e.g., requiring login-capable test user) could conflict with locked `foo`.
- **Study notes**:
  - Main assertions for this case are likely in `gshadow`/`group`; `shadow` is mostly environmental scaffolding.

