# Research: sources/base-system/shadow/tests/newuidmap/01_newuidmap/data/uid_map

Source group: `group-006594-65845cd7a0f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/newuidmap/01_newuidmap/data/uid_map`

**Purpose**
- Static fixture for a `newuidmap` test case (`01_newuidmap`), defining expected UID namespace mappings.

**Important symbols / configuration**
- Two mapping rows in kernel `uid_map` format:  
  `inside_uid  outside_uid  length`
- Row 1: `0 1000 1`  
  Maps container/user-namespace UID `0` to host UID `1000` for exactly 1 UID.
- Row 2: `1 1000000 1000`  
  Maps namespace UIDs `1..1000` to host UIDs `1000000..1000999`.

**Dependencies**
- Consumed by test logic around `newuidmap` in shadow test suite.
- Semantics depend on Linux user namespace UID map rules (`/proc/<pid>/uid_map` behavior).

**Integration role**
- Provides deterministic mapping input/expected data for validating multi-range UID mapping behavior:
  - privileged root-like UID remapped to a specific host user,
  - bulk subordinate UID range mapped separately.

**Risks / edge cases**
- Sensitive to whitespace parsing if test harness is strict.
- Assumes host-side subordinate ID ranges (e.g., around `1000000`) are valid in test environment.
- Off-by-one misunderstandings are possible if reader misinterprets `length` as end UID.

**Study notes**
- This fixture demonstrates a common rootless/container-style split mapping pattern.
- Useful to compare against companion fixtures (likely `gid_map`, input args, expected errors) to understand full `newuidmap` validation scope.

