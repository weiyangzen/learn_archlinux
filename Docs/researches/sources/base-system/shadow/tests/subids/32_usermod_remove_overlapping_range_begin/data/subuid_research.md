# Research: sources/base-system/shadow/tests/subids/32_usermod_remove_overlapping_range_begin/data/subuid

Source group: `group-007105-1e8024821946`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/32_usermod_remove_overlapping_range_begin/data/subgid`

- **Purpose**: Test fixture input for subordinate group ID mappings in a `shadow` subids regression test (`usermod_remove_overlapping_range_begin`).
- **Important symbols/config**:
  - Entry format: `name:start:count`.
  - `foo:109999:1` defines a single-ID subgid allocation for user `foo` (ID `109999` only).
- **Dependencies**:
  - Consumed by Shadow’s subid parsing and `usermod` test harness.
  - Semantics depend on `/etc/subgid`-style inclusive range interpretation (`start .. start+count-1`).
- **Integration role**:
  - Acts as baseline group-side state while the test exercises overlap-removal behavior (likely primarily on subuid logic, with subgid kept explicit for consistency).
- **Risks**:
  - Boundary/off-by-one handling at single-length ranges.
  - Potential mismatch if code treats `count` incorrectly as end value.
- **Study notes**:
  - This file is minimal by design; it isolates boundary behavior with a singleton range.

### `sources/base-system/shadow/tests/subids/32_usermod_remove_overlapping_range_begin/data/subuid`

- **Purpose**: Primary subordinate user ID fixture for overlap-removal behavior at range boundaries.
- **Important symbols/config**:
  - `foo:100001:9999` → range `100001..109999`.
  - `foo:209999:1` → isolated singleton `209999`.
  - Same user appears in multiple ranges, which is valid in subid files and important for fragmentation behavior.
- **Dependencies**:
  - Parsed by Shadow subuid utilities and exercised by `usermod` in this specific test case.
  - Requires correct inclusive arithmetic and range merge/split/remove logic.
- **Integration role**:
  - Provides a boundary-heavy baseline where one large range ends at `109999` plus an unrelated distant singleton, useful to verify targeted removal does not over-delete adjacent/non-overlapping allocations.
- **Risks**:
  - Off-by-one bugs when removing an overlapping segment near the beginning/end of a range.
  - Accidental deletion or mutation of the second non-adjacent range (`209999`).
  - Incorrect normalization of multiple entries per user.
- **Study notes**:
  - The values are chosen to force precise boundary math and ensure test assertions can detect unintended collateral edits.

