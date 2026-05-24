# Research: sources/base-system/shadow/tests/subids/26_usermod_add_overlapping_ranges/data/subuid

Source group: `group-007081-13c7116602b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/subids/26_usermod_add_overlapping_ranges/data/subgid`

- **Purpose**: Test fixture for subordinate GID allocation state in a `usermod` overlapping-range scenario.
- **Important symbols/config**:
  - Format appears to be `name:start:count`.
  - Entries for `foo`:
    - `100000:10000` → range `100000-109999`
    - `200000:10000` → range `200000-209999`
    - `100000:50502` → range `100000-150501`
  - The 1st and 3rd entries **overlap heavily** (same start, different length).
- **Dependencies**: Consumed by the Shadow test harness for subid/subgid logic (likely parsed as mock `subgid` data by `usermod`/subid library code).
- **Integration role**: Provides pre-test state to validate overlap detection/handling for subordinate group ID ranges.
- **Risks**:
  - If overlap checks are weak, conflicting grants for same user may be accepted.
  - Range math bugs (inclusive end handling) can misclassify overlap/non-overlap.
  - Duplicate-start records may trigger unstable behavior if parser assumes uniqueness.
- **Study notes**:
  - Confirm whether test expects rejection, merge, or preservation of overlapping lines.
  - Check whether entry order affects behavior (first-match vs full-scan validation).

## `sources/base-system/shadow/tests/subids/26_usermod_add_overlapping_ranges/data/subuid`

- **Purpose**: Companion fixture for subordinate UID allocation in the same overlapping-range test case.
- **Important symbols/config**:
  - Entries for `foo`:
    - `100000:10000` → `100000-109999`
    - `200000:10000` → `200000-209999`
    - `110000:10501` → `110000-120500`
  - Here, ranges are **non-overlapping** with the first line (adjacent boundary: `109999` then `110000`).
- **Dependencies**: Parsed by Shadow subid/subuid test machinery as mock `subuid` input.
- **Integration role**: Acts as control/contrast data alongside `subgid`; helps isolate behavior differences between overlapping and non-overlapping additions.
- **Risks**:
  - Off-by-one overlap logic could incorrectly flag adjacency as overlap.
  - Inconsistent validation between `subuid` and `subgid` paths could produce divergent outcomes.
- **Study notes**:
  - Verify whether the test is intentionally asymmetric (`subgid` overlapping vs `subuid` contiguous/non-overlapping).
  - Check if identical usernames across multiple lines are treated as legal multi-range assignments before overlap checks.

