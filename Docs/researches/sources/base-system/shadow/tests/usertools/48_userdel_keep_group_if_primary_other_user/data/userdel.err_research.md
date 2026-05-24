# Research: sources/base-system/shadow/tests/usertools/48_userdel_keep_group_if_primary_other_user/data/userdel.err

Source group: `group-007501-cb38e4642443`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/48_userdel_keep_group_if_primary_other_user/data/group`
- **Purpose**: Fixture for `/etc/group` state in a `userdel` test focused on preserving a group when it is still another user’s primary group.
- **Important symbols/configuration**:
  - `foo:x:1000:` defines group `foo` with GID `1000` and no listed supplementary members.
  - Many standard system groups are included to resemble a realistic account database.
- **Dependencies**:
  - Must be interpreted together with `passwd` (primary GID bindings) and `userdel.err` (expected diagnostic).
  - Semantics depend on `shadow` user/group parsing rules.
- **Integration role**:
  - Provides group namespace where `foo` is a deletion candidate.
  - Test condition hinges on GID `1000` being referenced as a primary group elsewhere.
- **Risks**:
  - If fixtures are edited and GID relationships drift, test intent can silently break.
  - Realistic baseline entries add noise; reviewers may miss the one critical line (`foo`).
- **Study notes**:
  - Group removal safety is based on **primary GID use in passwd**, not just group member list.

### `sources/base-system/shadow/tests/usertools/48_userdel_keep_group_if_primary_other_user/data/passwd`
- **Purpose**: Fixture for `/etc/passwd` entries establishing primary-group linkage needed for the keep-group behavior.
- **Important symbols/configuration**:
  - `foo2:x:1001:1000:::/bin/false` is key: user `foo2` has primary GID `1000` (group `foo`).
  - Standard service/system accounts provide realistic context.
- **Dependencies**:
  - GID `1000` must match `group` file’s `foo:x:1000:`.
  - `shadow` file must include matching `foo2` entry for account consistency.
- **Integration role**:
  - Encodes the reason `userdel` must not remove group `foo`: another user (`foo2`) still depends on it as primary.
- **Risks**:
  - Renaming/removing `foo2` or changing its GID invalidates core assertion.
  - Empty GECOS/home fields for `foo2` are unusual but acceptable in test fixtures; tools with strict validation might behave differently.
- **Study notes**:
  - This test exercises **primary-group ownership rules**, not supplementary group membership behavior.

### `sources/base-system/shadow/tests/usertools/48_userdel_keep_group_if_primary_other_user/data/shadow`
- **Purpose**: Fixture for `/etc/shadow` aligned with `passwd` users, enabling account-tool operations in test harnesses that expect complete user databases.
- **Important symbols/configuration**:
  - Contains `foo2:!:...` (locked password), consistent with a non-login test user.
  - Includes entries for all listed passwd users.
- **Dependencies**:
  - Username set should match `passwd` to avoid account DB inconsistency during test execution.
- **Integration role**:
  - Secondary support fixture; not the main assertion source, but needed for realistic `shadow`-suite tool behavior.
- **Risks**:
  - Missing/misaligned usernames between passwd/shadow can cause unrelated failures that mask `userdel` logic under test.
- **Study notes**:
  - Password hash/aging details are mostly incidental here; presence and username parity are the critical parts.

### `sources/base-system/shadow/tests/usertools/48_userdel_keep_group_if_primary_other_user/data/userdel.err`
- **Purpose**: Expected stderr output fixture asserting `userdel` behavior.
- **Important symbols/configuration**:
  - Exact expected message: `userdel: group foo is the primary group of another user and is not removed.`
- **Dependencies**:
  - Depends on `group` + `passwd` relationship (`foo` / GID `1000` / `foo2` primary group).
  - Depends on locale/error-string stability in test environment.
- **Integration role**:
  - Encodes the test oracle for the “keep group if still primary for other user” rule.
- **Risks**:
  - String-exact matching can be brittle across message wording or localization changes.
- **Study notes**:
  - Behavioral invariant under test: refusal to remove a group still serving as another account’s primary group.

