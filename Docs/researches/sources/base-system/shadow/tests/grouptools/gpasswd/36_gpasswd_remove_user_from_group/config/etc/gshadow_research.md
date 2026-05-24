# Research: sources/base-system/shadow/tests/grouptools/gpasswd/36_gpasswd_remove_user_from_group/config/etc/gshadow

Source group: `group-005879-025c75f22342`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Baseline group database for test `36_gpasswd_remove_user_from_group`; defines initial supplementary memberships before `gpasswd` mutation.
- **Important symbols/configuration**:
  - `users:x:100:bin,foo,root` is the key target state (multi-member group containing `foo`).
  - `daemon:x:1:foo` provides a second group where `foo` appears, useful to confirm scoped removal (only target group should change).
  - `foo:x:1000:` defines a primary group for user `foo`.
- **Dependencies**:
  - Must align with `passwd` user names (`bin`, `foo`, `root`) for meaningful membership semantics.
  - Paired with `gshadow` for secure group metadata consistency.
- **Integration role**: Input fixture consumed by `gpasswd` test harness; expected post-run diff should remove one member from one line.
- **Risks**:
  - If `group` and `gshadow` drift, tool behavior may vary (some tools trust `gshadow` first).
  - Presence of `foo` in multiple groups can hide incorrect broad deletions unless assertions are specific.
- **Study notes**: Track exact member ordering after mutation; some implementations preserve order, others rewrite list formatting.

### `config/etc/gshadow`
- **Purpose**: Secure group database companion to `/etc/group`; required for `gpasswd`-family operations.
- **Important symbols/configuration**:
  - `users:*:foo:bin,foo,root` is central: `foo` is both **admin** (3rd field) and **member** (4th field).
  - Most groups use locked password marker `*`; `crontab` and `Debian-exim` use `x`.
- **Dependencies**:
  - Name and membership coherence with `/etc/group` is required for deterministic test outcomes.
  - Admin/member semantics depend on `gpasswd` behavior under test (member deletion vs admin deletion).
- **Integration role**: Validates whether removal updates secure membership list, not just `/etc/group`.
- **Risks**:
  - Ambiguity: removing `foo` from `users` may need to handle both admin and member fields; test must define expected behavior clearly.
  - Inconsistent password markers (`*` vs `x`) can introduce unrelated parsing edge cases.
- **Study notes**: Check whether test asserts both fields in `users` entry after operation.

### `config/etc/passwd`
- **Purpose**: User identity fixture to back group membership resolution during test execution.
- **Important symbols/configuration**:
  - Relevant principals: `root` (uid 0), `bin` (uid 2), `foo` (uid 1000).
  - `foo:x:1000:1000:::/bin/false` indicates account exists but is non-login (fine for offline file mutation tests).
- **Dependencies**:
  - Group member names in `/etc/group` and `/etc/gshadow` should exist here for realistic validation.
  - Primary group IDs should map to `/etc/group` entries (`foo` gid 1000 exists).
- **Integration role**: Provides canonical account list so group-tool logic can validate target user existence.
- **Risks**:
  - Missing users in `passwd` could turn a membership-removal test into a user-resolution error path.
- **Study notes**: `nobody` exists in `passwd` while `nogroup` exists in `group`; this is normal Debian-style fixture background, likely not part of this case.

### `config/etc/shadow`
- **Purpose**: Password-aging/auth fixture completing account database set for chrooted or isolated shadow test environment.
- **Important symbols/configuration**:
  - `root` has a hash; most system users are locked with `*`; `Debian-exim` and `foo` use `!`.
  - Consistent aging fields (`12977/12991`, `0:99999:7`) keep auth policy noise low.
- **Dependencies**:
  - Must align by username with `/etc/passwd`; shadow tools often require pair validity.
- **Integration role**: Ensures account stack is structurally complete so `gpasswd` test focuses on group-file effects.
- **Risks**:
  - If shadow/passwd entries mismatch, some toolchains may fail before group mutation logic runs.
- **Study notes**: No direct group-membership data here; mainly a completeness fixture to avoid environmental side effects.

