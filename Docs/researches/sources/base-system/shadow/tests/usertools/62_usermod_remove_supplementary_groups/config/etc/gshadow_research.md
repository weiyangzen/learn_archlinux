# Research: sources/base-system/shadow/tests/usertools/62_usermod_remove_supplementary_groups/config/etc/gshadow

Source group: `group-007555-f1df09594811`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `config/etc/group`
- **Purpose**: Primary supplementary-group fixture for the `62_usermod_remove_supplementary_groups` test; encodes current group memberships before `usermod` runs.
- **Important symbols/config**:
  - `users:x:100:foo,bar` is the key shared supplementary group membership likely targeted for removal/update.
  - Per-user private groups exist: `foo:x:1000:` and `bar:x:1001:`.
  - Extra memberships create contrast cases: `floppy:x:25:foo`, `fax:x:21:bar`.
- **Dependencies**: Must align with usernames from `passwd`; should normally have corresponding group records in `gshadow`.
- **Integration role**: Acts as the canonical membership source that `usermod` edits; test likely validates post-operation group member lists.
- **Risks**:
  - Membership drift vs `gshadow` can mask whether failures are from logic or fixture inconsistency.
  - Broad system groups add noise; assertions should focus only on groups relevant to `foo`/`bar`.
- **Study notes**: Track expected deltas specifically for `users`, `floppy`, and `fax` when supplementary groups are removed.

### `config/etc/gshadow`
- **Purpose**: Secure group database companion fixture, used to validate group-admin/member synchronization behavior.
- **Important symbols/config**:
  - Most groups are `*`-locked, minimal admin/member fields.
  - `users:*::` has no listed members here, unlike `group` (`foo,bar` present there).
  - Missing `bar` group entry despite `group` containing `bar:x:1001:`.
- **Dependencies**: Logically paired with `group`; `usermod`/shadow tools may consult or regenerate it depending on operation path.
- **Integration role**: Secondary consistency surface; test may detect whether membership removal updates both databases or tolerates partial definitions.
- **Risks**:
  - Intentional or accidental `group`/`gshadow` mismatch can produce behavior differences across tool versions/build options.
- **Study notes**: Verify whether this test expects strict dual-file synchronization or only `group` mutation.

### `config/etc/passwd`
- **Purpose**: User identity fixture defining accounts manipulated by `usermod`.
- **Important symbols/config**:
  - Target accounts: `foo:x:1000:1000::/home/foo:/bin/false`, `bar:x:1001:1001::/home/foo:/bin/false`.
  - System accounts provide realistic baseline noise.
  - `bar` shares `/home/foo`, indicating fixture simplicity over real-world correctness.
- **Dependencies**: UID/GID pairs should match private groups in `group`; usernames must match `shadow` entries.
- **Integration role**: Supplies account existence and primary group mapping so supplementary-group updates can be applied correctly.
- **Risks**:
  - Nonstandard home/shell settings are unlikely to affect group logic but can confuse debugging if tests assume login-capable users.
- **Study notes**: For this scenario, primary GID retention (`1000`/`1001`) should remain unchanged while only supplementary memberships shift.

### `config/etc/shadow`
- **Purpose**: Authentication metadata fixture completing account dataset for shadow-utils tooling.
- **Important symbols/config**:
  - `foo` and `bar` are locked (`!`), consistent with non-login test accounts.
  - Password-aging fields are uniform, minimizing unrelated variation.
- **Dependencies**: Must include same usernames as `passwd`; generally orthogonal to supplementary-group logic.
- **Integration role**: Ensures account-management commands run in a realistic shadow-enabled environment.
- **Risks**:
  - If tooling unexpectedly validates login/password state during account modification, locked entries could change code paths.
- **Study notes**: Treat as environmental completeness; group-removal assertions should not depend on `shadow` mutations.

