# Research: sources/base-system/shadow/tests/subids/22_usermod_create_subgid_range/data/subgid

Source group: `group-007065-34b54fefbde0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/subids/22_usermod_create_subgid_range/data/subgid`

### Purpose
Test fixture input for a Shadow `subids` test (`22_usermod_create_subgid_range`).  
It seeds `/etc/subgid`-style data with one pre-existing subordinate GID range.

### Important Symbols / Configuration
- Entry: `foo:100000:501`
- Format matches `name:start:count` used by `subgid` files:
  - `name`: `foo`
  - `start`: `100000`
  - `count`: `501` (range length)

### Dependencies
- Consumed by Shadow test tooling around `usermod` and subordinate ID allocation.
- Depends on parser/semantics of `subgid` format in Shadow/libsubid behavior.

### Integration Role
Provides baseline state before the test action (likely creating or extending subgid ranges for a user via `usermod`).  
This fixture helps validate allocation logic against an existing occupied range.

### Risks
- Off-by-one misunderstandings: `count` is length, not end ID.
- Behavior may vary if test assumes sorted/non-overlapping ranges and fixture set is incomplete elsewhere.
- Single-line fixture limits coverage of conflict/fragmentation edge cases by itself.

### Study Notes
- Confirm in related test script how this fixture is installed (copied/mounted as `/etc/subgid` mock).
- Check expected post-`usermod` state to understand whether new ranges should append, skip, or merge around `100000:501`.
- Cross-read `subuid` companion fixtures/tests to compare allocation policy symmetry.

