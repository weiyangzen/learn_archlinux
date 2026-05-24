# Research: sources/base-system/shadow/tests/subids/71_useradd_subids_for_system/data/subuid

Source group: `group-007261-ecc2146cbe0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/71_useradd_subids_for_system/data/subgid`

**Purpose**
- Test fixture for subordinate GID mappings in a `shadow` subids test (`71_useradd_subids_for_system`).

**Important symbols / configuration**
- Single entry: `foo:100000:10000`
- Interpreted as `name:start:count`:
  - `name`: `foo`
  - `start`: `100000`
  - `count`: `10000`

**Dependencies**
- Consumed by tooling/tests that parse `subgid` files (likely `useradd`/libsubid behavior under test).
- Depends on standard subid file syntax being honored.

**Integration role**
- Provides preexisting subordinate GID allocation state for user `foo`.
- Likely paired with `subuid` fixture to validate consistent system-account behavior when running `useradd`.

**Risks**
- If parser assumptions differ (format/whitespace), test behavior may drift.
- Hardcoded range could conflict with other fixture expectations if reused outside isolated test context.

**Study notes**
- Verify in the test logic whether `foo` is expected to remain unchanged, be ignored, or constrain new allocations.
- Check if system-account path should allocate/skip subids and how this fixture affects that assertion.

---

### FILE: `sources/base-system/shadow/tests/subids/71_useradd_subids_for_system/data/subuid`

**Purpose**
- Test fixture for subordinate UID mappings in the same `shadow` subids test scenario.

**Important symbols / configuration**
- Single entry: `foo:100000:10000`
- Same `name:start:count` structure as `subgid`.

**Dependencies**
- Read by components that parse `subuid` mapping data during the `useradd` test flow.
- Coupled logically with the `subgid` fixture for symmetric UID/GID subordinate ranges.

**Integration role**
- Establishes initial subordinate UID state for `foo`.
- Supports assertions around how `useradd` handles subid files for system users.

**Risks**
- Any mismatch between expected UID/GID symmetry in the test and real parser behavior can hide edge cases.
- Static numeric window may mask bugs related to boundary/overlap handling if no additional cases exist.

**Study notes**
- Compare with neighboring subids tests to see whether this case specifically verifies “no new subids for system users” or “preserve existing mappings.”
- Confirm whether test harness rewrites these files or only reads them as baseline fixtures.

