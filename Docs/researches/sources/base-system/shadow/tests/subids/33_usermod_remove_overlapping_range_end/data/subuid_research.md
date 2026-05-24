# Research: sources/base-system/shadow/tests/subids/33_usermod_remove_overlapping_range_end/data/subuid

Source group: `group-007109-6798307433f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/subids/33_usermod_remove_overlapping_range_end/data/subgid`

- **Purpose**: Seed `subgid` test data for a `usermod` subid edge-case test (`remove_overlapping_range_end`).
- **Important symbols/configuration**:
  - Entry format appears to be `name:start:count`.
  - `foo:100000:5000` defines one contiguous subordinate GID allocation for user `foo` (range implied by start + count).
- **Dependencies**:
  - Consumed by Shadow test tooling that reads `/etc/subgid`-style files.
  - Paired with the sibling `subuid` fixture in the same test case.
- **Integration role**:
  - Provides the GID-side baseline so the test can validate how `usermod` updates/removes ranges near a boundary/overlap condition.
- **Risks**:
  - Boundary semantics depend on whether tooling treats end as inclusive/exclusive; off-by-one bugs are the likely target.
  - Small fixture with one line may miss multi-entry conflict behaviors on GID side.
- **Study notes**:
  - Compare this single GID range against the UID fixture’s split ranges to understand why the case is specifically “overlapping_range_end”.

### `sources/base-system/shadow/tests/subids/33_usermod_remove_overlapping_range_end/data/subuid`

- **Purpose**: Seed `subuid` test data for the same overlap-at-end `usermod` scenario.
- **Important symbols/configuration**:
  - Two entries for `foo`:
    - `foo:100000:1` (single-ID allocation)
    - `foo:200000:9999` (large second block)
  - Non-contiguous allocations create a fragmented baseline.
- **Dependencies**:
  - Consumed by Shadow subid parsing/updating logic and test harness.
  - Works together with `subgid` fixture to exercise UID/GID handling symmetry or divergence.
- **Integration role**:
  - Establishes multiple UID ranges so removal/modification logic can be tested at range ends and across separate blocks.
- **Risks**:
  - Split ranges can expose merge/split ordering bugs in update logic.
  - `count=1` is a classic edge value that may trigger special-case path issues.
- **Study notes**:
  - Track how test steps target each range and whether operations affect only one block or accidentally spill into the other.

