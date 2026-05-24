# Research: sources/base-system/shadow/tests/usertools/62_usermod_remove_supplementary_groups/data/gshadow

Source group: `group-007557-74b7aadeed49`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/62_usermod_remove_supplementary_groups/data/group`

- **Purpose**: Fixture for `/etc/group` in a `usermod` test focused on removing supplementary group memberships.
- **Important symbols/configuration**:
  - `users:x:100:foo,bar` is the key line: `foo` and `bar` are supplementary members of `users`.
  - User-private groups exist: `foo:x:1000:` and `bar:x:1001:`.
  - `fax:x:21:bar` provides another supplementary membership for `bar`.
  - Standard system groups (`root`, `daemon`, `sudo`, etc.) provide realistic baseline noise.
- **Dependencies**:
  - Parsed with shadow-utils group database logic (`/etc/group` semantics: `name:passwd:gid:members`).
  - Must be interpreted together with companion `gshadow` fixture for consistency-sensitive behavior.
- **Integration role**:
  - Acts as pre-state input for test case `62_usermod_remove_supplementary_groups`; expected post-state likely validates member-list edits after `usermod`.
- **Risks**:
  - Member lists are comma-delimited and order-sensitive in some assertions.
  - Realistic but dense fixture can hide which memberships are intentional test targets.
- **Study notes**:
  - Track `foo`/`bar` membership before/after test action, especially `users` and `fax`.
  - Verify whether assertions check only `group` or also synchronization with `gshadow`.

---

### `sources/base-system/shadow/tests/usertools/62_usermod_remove_supplementary_groups/data/gshadow`

- **Purpose**: Fixture for `/etc/gshadow` paired with the `group` file for the same `usermod` supplementary-group removal test.
- **Important symbols/configuration**:
  - `fax:*::bar` mirrors `bar` membership in `fax`.
  - `users:*::` has **no members**, while `group` has `users:x:100:foo,bar`.
  - `foo:*::` exists, but there is no `bar:*::` group entry.
  - Format follows `name:passwd:admins:members`.
- **Dependencies**:
  - Consumed by shadow-utils gshadow parsing/sync paths.
  - Semantically coupled to the `group` fixture for cross-file consistency behavior.
- **Integration role**:
  - Provides shadow-group state to test how `usermod` and related utilities handle/remove supplementary memberships when `group`/`gshadow` are not perfectly aligned.
- **Risks**:
  - Cross-file inconsistencies (`users` members mismatch; missing `bar` entry) may produce behavior that depends on sync policy and error handling.
  - Tests can become brittle if tooling auto-normalizes gshadow differently across versions.
- **Study notes**:
  - Inspect whether the test expects reconciliation, tolerance, or strict consistency checks.
  - Compare resulting `group` and `gshadow` after operation to understand intended authoritative source.

