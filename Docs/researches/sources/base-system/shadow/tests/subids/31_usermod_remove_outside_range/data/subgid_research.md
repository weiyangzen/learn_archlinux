# Research: sources/base-system/shadow/tests/subids/31_usermod_remove_outside_range/data/subgid

Source group: `group-007101-bb78b9052dc9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/31_usermod_remove_outside_range/data/subgid`

**Purpose**
- Test fixture for subordinate group ID mappings used by a `shadow` test case (`31_usermod_remove_outside_range`).

**Important Symbols / Configuration**
- Two ranges for user `foo`:
  - `foo:100000:10000`
  - `foo:200000:10000`
- Format appears to be `name:start:count` (standard `subgid` style).

**Dependencies**
- Consumed by shadow test tooling for `usermod`/subid behavior.
- Semantics depend on shadow’s parser for `/etc/subgid`-style files.

**Integration Role**
- Provides pre-test state with multiple non-overlapping subgid ranges.
- Enables validation that removing a range “outside” a target scope does not incorrectly alter unrelated ranges.

**Risks**
- If parser assumptions differ (delimiter/field meaning), test intent can be misread.
- Fixture is minimal; edge cases like overlaps, comments, malformed lines are not covered here.

**Study Notes**
- Compare this with expected post-operation fixture/output in the same test directory to confirm which range should remain/be removed.
- Verify whether test logic keys on exact range bounds vs. positional entry order.

---

### FILE: `sources/base-system/shadow/tests/subids/31_usermod_remove_outside_range/data/subuid`

**Purpose**
- Parallel test fixture for subordinate user ID mappings in the same test scenario.

**Important Symbols / Configuration**
- Same two ranges for `foo`:
  - `foo:100000:10000`
  - `foo:200000:10000`
- Same likely `name:start:count` structure as `/etc/subuid`.

**Dependencies**
- Used by the same shadow subid test pipeline, but for UID-side handling.
- Depends on shadow’s subuid parsing and `usermod` range-update logic.

**Integration Role**
- Mirrors `subgid` to ensure UID/GID behavior consistency under “remove outside range” operations.
- Supports regression detection when logic diverges between subuid and subgid paths.

**Risks**
- Symmetric fixtures can hide UID/GID-specific edge behavior if code paths differ internally.
- No explicit metadata/comments, so intent is inferred from test name and surrounding suite structure.

**Study Notes**
- Inspect sibling assertions/output files to confirm expected invariants:
  - unaffected range retention,
  - correct target-range deletion behavior,
  - UID/GID parity.

