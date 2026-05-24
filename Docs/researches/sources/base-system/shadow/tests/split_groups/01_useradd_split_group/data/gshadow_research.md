# Research: sources/base-system/shadow/tests/split_groups/01_useradd_split_group/data/gshadow

Source group: `group-006908-98377eab681c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/split_groups/01_useradd_split_group/data/group`
**Purpose**
- Seed `/etc/group` fixture for a `useradd` split-group test case.
- Models a system with mostly standard groups plus an intentionally split logical group.

**Important symbols/config**
- Group entry format: `name:passwd:GID:members`.
- `foo` appears twice with same GID `999`:
  - `foo:x:999:foo1,foo2`
  - `foo:x:999:foo3`
- This is the key split-group condition (same group spread across multiple lines).

**Dependencies**
- Must align with users in `passwd` (`foo1`, `foo2`, `foo3`).
- Should be interpreted alongside `gshadow` for secure-group metadata.

**Integration role**
- Provides the primary input for group membership parsing/merging behavior during `useradd`-related operations.

**Risks**
- Tools that assume unique group names may mishandle duplicate `foo` lines.
- Membership drift can occur if updates touch only one split line.

**Study notes**
- Focus on how shadow utilities aggregate same-name/same-GID entries and where new members are appended when group is split.

---

### FILE: `sources/base-system/shadow/tests/split_groups/01_useradd_split_group/data/gshadow`
**Purpose**
- Seed `/etc/gshadow` fixture paired with the split-group scenario.

**Important symbols/config**
- Format: `name:passwd:admins:members`.
- `foo:*::foo1,foo2,foo3` is a single consolidated member list, while `group` splits `foo` across two lines.
- `foo3:!::` indicates locked group password for group `foo3`.

**Dependencies**
- Names should match entries in `group`.
- Member usernames must exist in `passwd` for coherent account/group state.

**Integration role**
- Tests whether account/group tools maintain consistency between split `group` entries and consolidated `gshadow` membership.

**Risks**
- Potential inconsistency between `group` and `gshadow` representations if update code is not split-group aware.

**Study notes**
- Compare behavior of write paths: whether utilities rewrite `gshadow` as unified membership while preserving split representation in `group`.

---

### FILE: `sources/base-system/shadow/tests/split_groups/01_useradd_split_group/data/passwd`
**Purpose**
- Seed `/etc/passwd` fixture for users/groups referenced by the split-group test.

**Important symbols/config**
- Format: `user:passwd:UID:GID:gecos:home:shell`.
- Test users present:
  - `foo1` UID/GID `1000`, shell `/bin/false`
  - `foo2` UID/GID `1001`, shell `/bin/false`
  - `foo3` UID/GID `1002`, home `/home/foo3`, shell `/bin/sh`
- Mix of system users and regular-like users creates realistic baseline.

**Dependencies**
- Usernames map to members in `group`/`gshadow`.
- UIDs/GIDs should correspond to valid group entries where expected.

**Integration role**
- Supplies account identities used when validating group membership updates by `useradd` workflows.

**Risks**
- Divergent login shells/home fields among `foo*` users can hide assumptions in tests that treat them uniformly.

**Study notes**
- Track whether the test manipulates existing `foo*` users or adds a new user and then checks split-group insertion behavior.

---

### FILE: `sources/base-system/shadow/tests/split_groups/01_useradd_split_group/data/shadow`
**Purpose**
- Seed `/etc/shadow` fixture paired with `passwd` users for authentication-aging state.

**Important symbols/config**
- Format: `user:hash:lastchg:min:max:warn:inactive:expire:reserved`.
- `foo1`, `foo2`, `foo3` are locked (`!`), matching non-interactive/controlled test setup.
- `foo3` uses `@TODAY@` for `lastchg` instead of a fixed day number.

**Dependencies**
- Must match usernames in `passwd`.
- `@TODAY@` implies a test harness/template substitution step before execution.

**Integration role**
- Ensures user entries are complete enough for shadow-tools operations while keeping date-sensitive data stable in CI.

**Risks**
- If `@TODAY@` substitution fails, parser/test may break or compare against wrong expected state.
- Aging-field assumptions may vary across tool versions.

**Study notes**
- Confirm where `@TODAY@` is resolved and whether expected-output files account for dynamic day replacement.

