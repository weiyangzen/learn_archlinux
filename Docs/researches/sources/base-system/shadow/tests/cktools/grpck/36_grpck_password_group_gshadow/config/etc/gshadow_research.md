# Research: sources/base-system/shadow/tests/cktools/grpck/36_grpck_password_group_gshadow/config/etc/gshadow

Source group: `group-004943-a52371a37057`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Test fixture for `/etc/group` in a `grpck` scenario focused on group-password handling between `group` and `gshadow`.
- **Important symbols/config**:
  - Standard format: `group_name:passwd_field:gid:members`.
  - `users:x:100:foo` ties user `foo` as a supplementary member.
  - `foo:toto:1000:` is the key non-default case: explicit group password (`toto`) in `/etc/group`.
  - `crontab:x:101:` uses `x` password marker (typically meaning password data is in `/etc/gshadow`).
- **Dependencies**:
  - Must align with `/etc/gshadow` on group names/password semantics/member lists.
  - Member names should exist in `/etc/passwd` (`foo` does).
  - GID `1000` aligns with `foo` user primary GID in `/etc/passwd`.
- **Integration role**: Primary input to `grpck` consistency checks; likely compared field-by-field with `gshadow`.
- **Risks/edge signals**:
  - Legacy password field usage in `/etc/group` (`toto`) is unusual and security-sensitive outside tests.
  - Potential mismatch case against `/etc/gshadow` password data for same group.
- **Study notes**: Focus on how `grpck` treats non-`x` group password fields when `gshadow` exists.

### `config/etc/gshadow`
- **Purpose**: Companion secure group database for validating `grpck` behavior against `/etc/group`.
- **Important symbols/config**:
  - Standard format: `group_name:passwd:admins:members`.
  - `users:*::foo` mirrors `/etc/group` member `foo`.
  - `foo:foo::` is a standout entry: password field set to `foo` (not `*`/`!`).
  - `crontab:x::` mirrors `/etc/group`’s `x` marker usage.
- **Dependencies**:
  - Group set should match `/etc/group` (same names present, though ordering differs).
  - Members should map to valid passwd accounts (`foo` exists).
- **Integration role**: Source of truth for secure group password/admin/member data during `grpck`.
- **Risks/edge signals**:
  - Password-field semantics (`foo`, `x`, `*`) are intentionally mixed; parser/validator behavior is the test target.
  - Ordering differs from `/etc/group`; useful for confirming name-based (not positional) matching.
- **Study notes**: Check expected diagnostics for `foo` and `crontab` entries specifically.

### `config/etc/passwd`
- **Purpose**: User database backing membership and identity checks for `group`/`gshadow`.
- **Important symbols/config**:
  - `foo:x:1000:1000:::/bin/false` provides user `foo` with primary GID `1000`.
  - System accounts and service users are present for broad baseline realism.
- **Dependencies**:
  - `foo` user supports `users` group membership and `foo` group ownership expectations.
  - Username set should correspond to any group member references.
- **Integration role**: Secondary validation source for `grpck` when checking group members exist as users.
- **Risks/edge signals**:
  - Minimal shell/home setup for `foo` is test-oriented; not production profile.
- **Study notes**: The key linkage is `foo` existence and GID alignment with `/etc/group` entry `foo:...:1000`.

### `config/etc/shadow`
- **Purpose**: Password-aging/auth fixture for passwd users; mostly supportive context for account consistency.
- **Important symbols/config**:
  - `root` has hashed password; many system accounts use `*`; `Debian-exim` and `foo` use `!` (locked).
  - Field structure includes last change and aging values.
- **Dependencies**:
  - Should match usernames in `/etc/passwd` (it does, including `foo`).
- **Integration role**: Not the core of `grpck`, but ensures complete account dataset in this test environment.
- **Risks/edge signals**:
  - Contains real-looking hash material for `root` (fixture data); avoid reuse outside tests.
- **Study notes**: Main relevance is completeness/consistency of user records while testing group/gshadow password logic.

