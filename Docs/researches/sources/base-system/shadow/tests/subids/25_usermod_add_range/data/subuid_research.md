# Research: sources/base-system/shadow/tests/subids/25_usermod_add_range/data/subuid

Source group: `group-007077-1861817029e1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/25_usermod_add_range/data/subgid`

**Purpose**
- Test fixture input for subordinate GID handling in the `shadow` test case `25_usermod_add_range`.
- Represents existing `subgid` allocations for user `foo` before/after `usermod` operations (exact phase not shown in snippet).

**Important symbols / configuration**
- Line format appears as `name:start:count`.
- Entries:
  - `foo:100000:10000`
  - `foo:150000:502`
- Two ranges exist for the same user, which is important for add/merge/overlap logic testing.

**Dependencies**
- Consumed by the shadow test harness under `tests/subids/...`.
- Semantically tied to tools that parse `subgid` files (e.g., `usermod`/libsubid behavior in the test suite).

**Integration role**
- Provides deterministic baseline/state data for validating how range additions are applied to subordinate group IDs.

**Risks**
- Multiple ranges for one user can expose edge cases: ordering assumptions, overlap detection, duplicate handling, and normalization behavior.
- Small second range (`502`) may be intentional boundary coverage; incorrect parser assumptions could mis-handle it.

**Study notes**
- Compare with expected-output files in the same test directory to confirm whether ranges are appended, merged, or preserved as separate records.
- Check whether test asserts exact textual ordering vs. set-equivalence of ranges.

---

### FILE: `sources/base-system/shadow/tests/subids/25_usermod_add_range/data/subuid`

**Purpose**
- Test fixture input for subordinate UID handling in the same `25_usermod_add_range` scenario.
- Encodes pre-existing `subuid` mappings for `foo`.

**Important symbols / configuration**
- Same apparent `name:start:count` structure.
- Entries:
  - `foo:100000:10000`
  - `foo:120000:501`
- Second range differs from `subgid` fixture (`start=120000`, `count=501`), suggesting UID/GID paths are tested with non-identical values.

**Dependencies**
- Read by the test framework and subordinate-ID parsing/management logic for user modifications.
- Coupled with `subgid` fixture to validate dual-path behavior (UID and GID).

**Integration role**
- Supplies controlled subordinate UID state to verify `usermod` range-add behavior without relying on host system state.

**Risks**
- Potential overlap/adjacency semantics may be under test; incorrect handling could cause unintended range merge/split behavior.
- Divergence from `subgid` values can reveal bugs where UID/GID logic is incorrectly shared or hardcoded.

**Study notes**
- Inspect corresponding test driver/assertions to determine if this file is input-only or compared as golden output.
- Validate whether the test expects preservation of multiple entries per user and exact range arithmetic.

