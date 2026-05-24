# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/node/possible

Source group: `group-031609-bcd13b3df21d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/node/online`

- **Purpose**
  - Fixture value for mocked sysfs `.../node/online`, encoding which NUMA node IDs are online in the `linux-subcores2` host snapshot.
  - Content `0-1,16-17` means online nodes are `{0,1,16,17}` (Linux bitmap-list syntax).

- **Important symbols/config**
  - Parsed through `virFileReadValueBitmap(...)` in test mocks.
  - Directly drives:
    - `virNumaGetMaxNode()` (`virBitmapLastSetBit`) in `tests/virnumamock.c` -> max node becomes `17`.
    - `virNumaNodeIsAvailable(node)` in `tests/virnumamock.c`.

- **Dependencies**
  - Depends on bitmap parser accepting range/comma syntax.
  - Must stay coherent with sibling fixture directories:
    - `node/node0`, `node/node1`, `node/node16`, `node/node17` (present meminfo files).
  - Interacts indirectly with `cpu/online` and `cpu/present` fixture data for host topology tests.

- **Integration role**
  - Acts as authoritative NUMA availability map in the `subcores2` scenario (PPC64 subcores with partial online topology).
  - Feeds host-capability/topology test paths via mocked `/sys/devices/system`.

- **Risks**
  - If IDs change without updating `node/node*/meminfo`, tests may pass some paths but fail topology/memory expectations elsewhere.
  - High sparse IDs (jump to 16/17) are intentional edge coverage; “normalizing” to contiguous IDs would reduce test value.

- **Study notes**
  - This file is tiny but semantically high-impact: it sets the mock NUMA shape and upper bound.
  - Good check when debugging `subcores2`: confirm parsed bitmap matches `{0,1,16,17}` and max node `17`.

---

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/node/possible`

- **Purpose**
  - Fixture value for mocked sysfs `.../node/possible`, representing kernel-possible NUMA node ID range.
  - Content `0-255` indicates capacity for node IDs up to `255`, regardless of online subset.

- **Important symbols/config**
  - Uses same Linux bitmap-list syntax (`start-end`).
  - In this worktree scan, no direct test helper reference to `node/possible` was found in `tests/` mock readers; it appears primarily as completeness/realism of sysfs snapshot.

- **Dependencies**
  - Conceptually paired with `node/online`; `possible` is superset, `online` is active subset.
  - Relies on consumers (if any) interpreting it as capability range, not availability.

- **Integration role**
  - Provides realistic platform envelope for large-node systems in `subcores2`.
  - Supports fidelity of captured `/sys/devices/system/node` layout even when specific tests currently key on `online`.

- **Risks**
  - If reduced accidentally (for example to `0-17`), future code/tests that begin reading `node/possible` could lose large-ID coverage.
  - If made inconsistent with scenario intent (large possible, sparse online), edge-case behavior around hotplug/capacity may be under-tested.

- **Study notes**
  - Treat as forward-compat fixture data: not heavily consumed today (from visible mocks), but important for snapshot integrity.
  - Keep aligned with “large possible topology + sparse online nodes” test narrative.

