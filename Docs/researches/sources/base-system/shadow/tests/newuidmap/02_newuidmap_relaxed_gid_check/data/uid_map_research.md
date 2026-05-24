# Research: sources/base-system/shadow/tests/newuidmap/02_newuidmap_relaxed_gid_check/data/uid_map

Source group: `group-006597-828f6b3ed768`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newuidmap/02_newuidmap_relaxed_gid_check/data/uid_map`

**Purpose**
- Test fixture for `newuidmap` behavior in the `relaxed_gid_check` scenario.
- Defines the UID translation ranges expected/used during the test.

**Important symbols / configuration**
- Line 1: `0 1000 1`
  - Maps container UID `0` to host UID `1000` for length `1` (root inside namespace -> one host UID).
- Line 2: `1 1000000 1000`
  - Maps container UIDs starting at `1` to host UIDs starting at `1000000` for length `1000`.

**Dependencies**
- Consumed by test harness/scripts in the same test case directory (`newuidmap` tests under `shadow`).
- Semantics depend on Linux user namespace UID map format (`inside_uid outside_uid count`).

**Integration role**
- Provides deterministic UID map input for validating `newuidmap` behavior when GID checks are relaxed in this specific test case.
- Likely paired with sibling fixtures (e.g., `gid_map`, expected outputs, or driver scripts) to assert pass/fail conditions.

**Risks / edge considerations**
- Off-by-one misunderstandings: first range is length `1`, so only UID `0` is covered there.
- If test environment lacks matching subordinate UID allocations, runtime behavior may differ.
- Formatting is whitespace-tolerant but structural changes (column order/count) would break parser expectations.

**Study notes**
- Useful minimal example of mixed mapping: a single privileged UID plus a bulk unprivileged range.
- Good reference for understanding how test fixtures encode namespace identity boundaries in `shadow` test suites.

