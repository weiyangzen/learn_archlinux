# Research: sources/base-system/shadow/tests/grouptools/groupadd/02_groupadd_add_group_GID_MIN/data/gshadow

Source group: `group-006018-ad7e3d97fe6f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/grouptools/groupadd/02_groupadd_add_group_GID_MIN/data/group`

- **Purpose**
  - Seed `/etc/group` fixture for a `groupadd` test case focused on `GID_MIN` behavior (from directory name).
  - Provides a realistic pre-existing namespace of system and regular groups before test execution.

- **Important symbols / configuration**
  - Format is standard `group_name:passwd_placeholder:gid:members`.
  - Dense low GID system groups (`0` through `102` with gaps), plus:
    - `users:x:100:`
    - `foo:x:1000:`
    - `nogroup:x:65534:`
  - Presence of `foo` at `1000` is likely the key boundary marker for minimum regular-group allocation scenarios.

- **Dependencies**
  - Consumed by shadow test harness and `groupadd` logic that parses `/etc/group`.
  - Implicitly paired with matching `gshadow` fixture in same test directory.

- **Integration role**
  - Acts as baseline state for assertions about newly assigned GID when `groupadd` runs under `GID_MIN` constraints.
  - Supports collision/next-free-GID selection logic validation.

- **Risks**
  - Test assumptions are tightly coupled to exact numeric landscape; adding/removing entries can shift expected allocation outcomes.
  - If `GID_MIN` defaults/config differ across environments, expectations may drift unless fully sandboxed by test harness.

- **Study notes**
  - Compare this fixture with expected post-run output in the same test case to confirm whether allocator chooses first free ID at/above configured minimum.
  - Track how existing `1000` influences “already taken” vs “start-from” behavior.

---

## `sources/base-system/shadow/tests/grouptools/groupadd/02_groupadd_add_group_GID_MIN/data/gshadow`

- **Purpose**
  - Companion `/etc/gshadow` fixture aligned with the `group` seed file for the same `groupadd` test.

- **Important symbols / configuration**
  - Format is `group_name:passwd:admins:members`.
  - Most entries use locked marker `*`; some use `x`; `foo` uses `!`.
  - Group name set mirrors `group` fixture, maintaining one-to-one structural consistency.

- **Dependencies**
  - Used by shadow suite components that require synchronized `group`/`gshadow` state.
  - Dependent on group-name parity with `data/group`; mismatches would invalidate test semantics.

- **Integration role**
  - Ensures group creation/update path can be validated across both public and shadow group databases, not only `/etc/group`.
  - Prevents false positives where `group` updates succeed but `gshadow` handling regresses.

- **Risks**
  - Inconsistent lock/password markers (`*`, `x`, `!`) may hide parser edge cases if test assertions only check GID behavior.
  - Any divergence from `group` entries can cause failures unrelated to `GID_MIN`, increasing diagnostic noise.

- **Study notes**
  - Verify whether this specific test asserts `gshadow` mutation directly or only relies on successful command completion.
  - Useful follow-up: inspect neighboring tests to map intended semantics of marker variation (`*` vs `x` vs `!`).

