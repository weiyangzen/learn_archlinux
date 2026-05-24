# Research: sources/base-system/shadow/tests/grouptools/groupmod/02_groupmod_change_gid_change_primary_group/data/passwd

Source group: `group-006168-be6f5ea9cc55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/02_groupmod_change_gid_change_primary_group/data/group`

- **Purpose**: Static `/etc/group` fixture for a `groupmod` test case focused on changing a group GID where that group is also a user’s primary group.
- **Important symbols/configuration**:
  - Canonical format: `group_name:x:GID:members`.
  - Target-relevant entry: `foo:x:1001:` (no supplemental members listed).
  - Broad set of baseline system groups (`root`, `daemon`, `users`, `nogroup`, etc.) creates realistic namespace pressure.
- **Dependencies**:
  - Consumed by shadow test tooling that emulates account DB operations via flat files.
  - Semantics depend on libc/NSS-compatible parsing of group records.
- **Integration role**:
  - Provides pre-change group-state input; expected to be mutated by `groupmod` during test execution.
  - Must align with `passwd` fixture to validate primary-group propagation behavior.
- **Risks / edge points**:
  - GID collisions could invalidate expected behavior if test mutates to an already-used GID.
  - Empty member list for `foo` means validation must rely on primary-group linkage in `passwd`, not supplementary group membership.
- **Study notes**:
  - Key cross-file invariant here is `foo` group GID `1001`, which should match `foo` user primary GID in `passwd` before mutation.

### FILE: `sources/base-system/shadow/tests/grouptools/groupmod/02_groupmod_change_gid_change_primary_group/data/passwd`

- **Purpose**: Static `/etc/passwd` fixture paired with the group fixture to verify user primary GID handling when a group’s GID is changed.
- **Important symbols/configuration**:
  - Canonical format: `user:x:UID:GID:gecos:home:shell`.
  - Target-relevant entry: `foo:x:1000:1001:::/bin/false`.
  - `foo` has primary GID `1001`, intentionally matching `group` file’s `foo` group.
- **Dependencies**:
  - Parsed by shadow account-management tools in test mode.
  - Behavior under test depends on synchronization logic between group DB updates and passwd primary-GID fields.
- **Integration role**:
  - Baseline user DB input used to assert whether `groupmod` updates dependent primary GIDs when group GID changes.
  - Works jointly with `group` fixture; neither file alone can validate this scenario.
- **Risks / edge points**:
  - If test harness doesn’t enable primary-GID update semantics (or uses flags that disable it), expected result may differ.
  - Minimal `foo` metadata (empty gecos/home) is fine for this test but can hide unrelated parser assumptions.
- **Study notes**:
  - Critical assertion point is post-change `foo` GID in passwd; this fixture establishes the precondition unambiguously (`1001`).

