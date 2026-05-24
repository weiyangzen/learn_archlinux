# Research: sources/base-system/shadow/tests/subids/30_usermod_remove_range_partial_end/data/subuid

Source group: `group-007097-f93620359da9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/30_usermod_remove_range_partial_end/data/subgid`

**Purpose**
- Test fixture representing subordinate GID allocations before/after a `usermod` range-removal scenario (“partial end” case).

**Important symbols / configuration**
- Entry: `foo:100000:5000`
- Format appears to be `name:start:count` (standard `subgid`-style line structure).

**Dependencies**
- Consumed by Shadow test harness under `tests/subids/...`.
- Semantics depend on `usermod` subid handling logic and parser for `subgid` files.

**Integration role**
- Acts as deterministic input data for a specific edge-case test where only part of a range end is removed.
- Paired with companion `subuid` fixture to validate UID/GID behavior consistency.

**Risks**
- Off-by-one interpretation of `count` vs end boundary can cause false pass/fail.
- If parser tolerates malformed whitespace/comments differently, fixture minimalism may miss robustness issues.

**Study notes**
- Compare expected post-operation output in the same test case to verify whether truncation/removal uses inclusive or exclusive end math.
- Confirm whether GID behavior is intentionally symmetric with UID behavior in this scenario.

---

### FILE: `sources/base-system/shadow/tests/subids/30_usermod_remove_range_partial_end/data/subuid`

**Purpose**
- Test fixture for subordinate UID allocations targeting a partial-end removal behavior in `usermod`.

**Important symbols / configuration**
- Entries:
  - `foo:100000:1`
  - `foo:200000:9999`
- Same apparent `name:start:count` structure, with split ranges for one user.

**Dependencies**
- Used by the same Shadow subid test harness and `usermod` subuid manipulation code paths.
- Likely evaluated alongside CLI options/expected outputs defined elsewhere in this test directory.

**Integration role**
- Provides multi-line, same-user UID state to test selective range edits near range boundaries.
- Validates correct handling when one tiny range (`count=1`) and one large range coexist.

**Risks**
- Boundary-sensitive counts (`1`, `9999`) are prone to fencepost bugs in remove/merge logic.
- Multiple lines for one user may expose ordering/normalization assumptions in update code.

**Study notes**
- Check whether operation targets first range, second range, or overlap across both.
- Inspect expected fixture/result files to understand whether tool preserves line order or rewrites canonicalized ranges.

