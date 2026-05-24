# Research: sources/base-system/shadow/tests/subids/24_usermod_create_subids_overlapping_ranges/data/subuid

Source group: `group-007073-8eda62fe909b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/24_usermod_create_subids_overlapping_ranges/data/subgid`

**Purpose**
- Test fixture for subordinate GID allocation conflict handling in `shadow` subids tests (specifically overlapping ranges for `usermod` flows).

**Important symbols / configuration**
- Record format: `login:start:count`.
- All entries target user `foo`:
  - `foo:100000:402` → range `100000-100401`
  - `foo:100500:1002` → range `100500-101501`
  - `foo:100000:502` → range `100000-100501`
- Contains:
  - Duplicate start (`100000`) with different counts.
  - Multi-overlap scenario:
    - First and third ranges overlap heavily.
    - Third and second touch/overlap at `100500-100501`.

**Dependencies**
- Parsed by shadow subid/subgid handling logic and test harness for case `24_usermod_create_subids_overlapping_ranges`.

**Integration role**
- Provides preexisting conflicting `subgid` state to validate whether `usermod` create/extend behavior correctly detects and handles overlaps.

**Risks**
- Off-by-one interpretation of `count` (inclusive end vs exclusive end) changes overlap verdict.
- Duplicate-start handling may differ by parser path (first-match vs accumulate vs reject).

**Study notes**
- This fixture is intentionally non-canonical (unsanitized/conflicting) and is likely used to test rejection/normalization behavior rather than normal operation.

---

## FILE: `sources/base-system/shadow/tests/subids/24_usermod_create_subids_overlapping_ranges/data/subuid`

**Purpose**
- Companion fixture for subordinate UID overlap behavior in the same `usermod` overlap test scenario.

**Important symbols / configuration**
- Same format: `login:start:count`.
- Entries for `foo`:
  - `foo:200011:10` → `200011-200020`
  - `foo:200000:11` → `200000-200010` (adjacent to previous, no overlap)
  - `foo:100000:1001` → `100000-101000`
  - `foo:101000:501` → `101000-101500`
- Notable properties:
  - Unsorted order.
  - Boundary-sharing pair at `101000` between third and fourth ranges (overlap if inclusive-end semantics are used).

**Dependencies**
- Consumed by shadow subuid logic and the subids test harness for overlap checks.

**Integration role**
- Supplies mixed adjacent and overlapping UID ranges to exercise overlap detection edge cases in `usermod` subid creation.

**Risks**
- Boundary case (`101000`) is semantics-sensitive; exclusive-end interpretation would make these non-overlapping.
- Unsorted input may expose ordering-dependent bugs.

**Study notes**
- Useful for validating that implementation distinguishes true adjacency (`200000-200010` then `200011-200020`) from overlap-at-boundary cases.

