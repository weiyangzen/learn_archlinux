# Research: sources/base-system/shadow/tests/grouptools/gpasswd/72_gpasswd-M-A/config/etc/gshadow

Source group: `group-006009-ee759506335a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/grouptools/gpasswd/72_gpasswd-M-A/config/etc/group`
- **Purpose**: Baseline group database fixture for a `gpasswd` test case (`72_gpasswd-M-A`), likely validating member/admin list mutation behavior.
- **Important symbols/configuration**:
  - Canonical system groups plus test-relevant entries: `users:x:100:foo,bin` and `foo:x:1000:`.
  - `users` already has a populated member list (`foo,bin`), making it a clear before/after target for `-M`.
  - Password field is `x` for all groups, meaning group auth metadata is expected in `gshadow`.
- **Dependencies**:
  - Must align with `gshadow` group names and membership for consistency.
  - References users that must exist in `passwd` (`foo`, `bin`).
- **Integration role**: Primary public group source that tools read/write; test likely checks that `gpasswd` updates `group` and `gshadow` coherently.
- **Risks**:
  - Member ordering (`foo,bin`) may matter in golden-output comparisons.
  - Any mismatch with `gshadow` can cause false failures unrelated to target behavior.
- **Study notes**: Focus on `users` and `foo` entries first; most other groups are noise/background for realism.

### `sources/base-system/shadow/tests/grouptools/gpasswd/72_gpasswd-M-A/config/etc/gshadow`
- **Purpose**: Shadow group metadata fixture paired with `etc/group`, including secure/admin/member fields used by `gpasswd`.
- **Important symbols/configuration**:
  - Format is `group:passwd:admins:members`.
  - `users:*::foo,bin` mirrors `group` membership and has empty admin list (key for `-A` testing).
  - Most groups use `*` (locked/disabled group password style); `crontab` and `Debian-exim` use `x`.
- **Dependencies**:
  - Group names must match `etc/group`.
  - Member usernames must exist in `etc/passwd`.
- **Integration role**: Authoritative location for group admins and member list semantics that `gpasswd` directly manipulates.
- **Risks**:
  - Divergence from `etc/group` after mutation is a classic sync bug.
  - Empty admin fields across entries provide sparse baseline; easy to detect unintended global edits.
- **Study notes**: For `-A`, inspect only third field transitions; for `-M`, inspect fourth field and mirror in `group`.

### `sources/base-system/shadow/tests/grouptools/gpasswd/72_gpasswd-M-A/config/etc/passwd`
- **Purpose**: User account fixture ensuring referenced group members/admins exist and UID/GID mappings are realistic.
- **Important symbols/configuration**:
  - Contains `foo:x:1000:1000:::/bin/false` (test user).
  - Contains `bin:x:2:2:...` (system account), used as existing member in `users`.
  - Service/system users provide realistic environment noise.
- **Dependencies**:
  - Usernames referenced in `group`/`gshadow` member lists (`foo`, `bin`) must resolve here.
  - Primary GIDs should map to valid groups in `etc/group`.
- **Integration role**: Identity source used during `gpasswd` validation of member/admin usernames.
- **Risks**:
  - Non-login shells (`/bin/false`) are irrelevant to group editing but can confuse manual interpretation.
  - Missing referenced users would turn a membership test into a user-validation failure.
- **Study notes**: Validate only account existence and names; password/login fields are not central for this group-tool test.

### `sources/base-system/shadow/tests/grouptools/gpasswd/72_gpasswd-M-A/config/etc/shadow`
- **Purpose**: Shadow password fixture completing account database realism for the test environment.
- **Important symbols/configuration**:
  - Most service accounts are locked (`*`); `Debian-exim` and `foo` use `!` (also locked).
  - `root` has a hash; aging fields are populated consistently.
- **Dependencies**:
  - Must stay username-aligned with `etc/passwd`.
  - Not directly tied to `group`/`gshadow` edits but required for coherent NSS/auth fixture state.
- **Integration role**: Supports full account-file set expected by tooling/test harness even when focus is group mutation.
- **Risks**:
  - Usually low for `gpasswd -M/-A`; accidental coupling in harness scripts could still break if usernames drift.
- **Study notes**: Treat as supporting context; prioritize consistency checks, not credential semantics, for this work item.

