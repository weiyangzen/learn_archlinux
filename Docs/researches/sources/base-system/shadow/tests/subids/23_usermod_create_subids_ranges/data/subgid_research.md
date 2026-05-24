# Research: sources/base-system/shadow/tests/subids/23_usermod_create_subids_ranges/data/subgid

Source group: `group-007069-a74b98423a75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/23_usermod_create_subids_ranges/data/subgid`

### Purpose
Fixture input for a `shadow` test case around `usermod` subid range creation (`23_usermod_create_subids_ranges`).  
Represents preexisting subordinate GID (`/etc/subgid`-style) allocations for user `foo`.

### Important Symbols / Configuration
- Record format: `name:start:count`
- Entries:
  - `foo:102000:501`
  - `foo:101000:502`
  - `foo:100000:502`
- Notable properties:
  - Same user repeated with multiple ranges.
  - Ranges are out of sorted order in file (descending starts).
  - Adjacent/near-adjacent starts with differing sizes (`501` vs `502`).

### Dependencies
- Parsed by shadow subid handling logic under test (likely test harness invoking `usermod` and reading this fixture).
- Semantics depend on subid parser/range-merging or range-allocation behavior in `shadow`.

### Integration Role
Provides baseline GID state to verify how `usermod` adds/creates new ranges when existing multiple ranges already exist for the same account.

### Risks
- Out-of-order fixtures can expose sort/normalization assumptions; if code assumes sorted input, behavior may differ.
- Duplicate user with multiple blocks may trigger merge/collision edge cases.
- Off-by-one/overlap bugs are plausible due to close starts and nonuniform counts.

### Study Notes
- Compare expected post-operation output for this test to confirm whether logic sorts, appends, merges, or preserves original order.
- Check whether test validates non-overlap explicitly or only line presence.

---

## FILE: `sources/base-system/shadow/tests/subids/23_usermod_create_subids_ranges/data/subuid`

### Purpose
Companion fixture for subordinate UID ranges (`/etc/subuid`-style) in the same `usermod` subid-range creation test.

### Important Symbols / Configuration
- Record format: `name:start:count`
- Entries:
  - `foo:100000:501`
  - `foo:101000:501`
- Notable properties:
  - Two existing ranges for `foo`.
  - Consistent count (`501`) across both entries.
  - Appears sorted ascending by start (unlike `subgid` fixture).

### Dependencies
- Consumed by the same subid test harness and subordinate-ID parsing/allocation code path.
- Paired with `subgid` fixture to test UID/GID handling symmetry or divergence.

### Integration Role
Defines initial UID allocation landscape before `usermod` creates additional ranges; used to validate allocation algorithm decisions against an already multi-range user.

### Risks
- Potential overlap/adjacency interpretation issues if allocator computes next range incorrectly.
- Different ordering characteristics between `subuid` and `subgid` fixtures may mask or reveal inconsistent UID vs GID code paths.

### Study Notes
- Inspect expected outputs to see whether UID and GID behaviors are intentionally different.
- Verify whether allocator chooses “highest end + 1”, first-fit, or config-driven placement for new ranges.

