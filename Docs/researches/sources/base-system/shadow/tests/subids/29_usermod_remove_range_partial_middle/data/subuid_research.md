# Research: sources/base-system/shadow/tests/subids/29_usermod_remove_range_partial_middle/data/subuid

Source group: `group-007093-6f3ca4afeb42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/29_usermod_remove_range_partial_middle/data/subgid`

### Purpose
Test fixture data for subordinate group IDs (`subgid`) in a `usermod` range-removal scenario (case name suggests removing a middle portion of ranges).

### Important symbols / configuration
- Format appears to be `name:start:count`.
- Entries:
  - `foo:100000:5000` → range likely `100000..104999`
  - `foo:109999:1` → single-ID range at `109999`
- Same user (`foo`) has multiple disjoint allocations.

### Dependencies
- Consumed by shadow test logic for subid parsing/manipulation.
- Interacts with companion `subuid` fixture in the same test case.

### Integration role
Acts as pre/post-state (or input state) for validating how `usermod` edits subordinate GID ranges when the removed segment affects part of a larger layout.

### Risks / edge cases
- Non-contiguous ranges can expose merge/split bugs.
- Single-length range (`count=1`) is a boundary case for off-by-one handling.
- If ordering assumptions exist, fixture ordering may affect parser/update behavior.

### Study notes
- Check whether test expects normalization (sorted/merged) after mutation.
- Verify whether removed middle segment should preserve untouched fragments exactly.

---

## FILE: `sources/base-system/shadow/tests/subids/29_usermod_remove_range_partial_middle/data/subuid`

### Purpose
Test fixture for subordinate user IDs (`subuid`) for the same partial-middle-removal `usermod` scenario.

### Important symbols / configuration
- Format appears to be `name:start:count`.
- Entries for `foo`:
  - `100000:1` (single UID)
  - `200000:5000` (large block)
  - `207001:2999` (second large block, separated by a gap)
  - `106000:4000` (another block, out of numeric order in file)
- Mix of tiny and large ranges, plus non-sorted entry order.

### Dependencies
- Parsed by shadow subid tooling/tests.
- Cross-validated alongside `subgid` behavior for consistent `usermod` handling across UID/GID maps.

### Integration role
Provides a complex UID allocation layout to ensure partial deletions in the middle do not corrupt unrelated segments or reorder incorrectly.

### Risks / edge cases
- Out-of-order lines can reveal whether logic depends on sorted input.
- Multiple disjoint ranges for same user may trigger incorrect coalescing/splitting.
- Single-entry range and large-count ranges stress different code paths.

### Study notes
- Confirm expected final file ordering policy (preserve input order vs canonical sort).
- Inspect whether gaps are intentionally preserved after operation.
- Validate off-by-one math at each block boundary when “middle” removal is applied.

