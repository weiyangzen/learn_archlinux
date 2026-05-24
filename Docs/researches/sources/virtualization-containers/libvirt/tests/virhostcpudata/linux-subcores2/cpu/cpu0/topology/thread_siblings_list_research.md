# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu0/topology/thread_siblings_list

Source group: `group-031434-727f73345658`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu0/topology/core_id`
- **Purpose:** Test fixture value mirroring Linux sysfs `core_id` for `cpu0` in a `virhostcpudata` scenario.
- **Important symbol/config:** `32` (the core identifier assigned to logical CPU 0 in this topology dataset).
- **Dependencies:** Interpreted alongside other topology fixture files (`physical_package_id`, sibling lists) by libvirt host-CPU-data parsing tests.
- **Integration role:** Helps validate libvirt correctly ingests non-trivial core numbering (core ID not matching CPU index).
- **Risks:** Tests may overfit this unusual mapping if code assumes contiguous or CPU-index-aligned core IDs.
- **Study notes:** Cross-check all `cpu*/topology/core_id` entries in this fixture for uniqueness/repetition patterns.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu0/topology/core_siblings_list`
- **Purpose:** Fixture for package-level sibling mask/list as exposed by Linux topology for `cpu0`.
- **Important symbol/config:** `0,8,16,24,32` (logical CPUs sharing the same core-sibling domain).
- **Dependencies:** Must be consistent with `physical_package_id` and all peer CPUs’ sibling lists in the same fixture tree.
- **Integration role:** Exercises libvirt parsing/normalization of CPU list syntax and sibling-domain relationships.
- **Risks:** Parser bugs around comma-separated lists or non-dense CPU IDs can mis-detect topology/capacity.
- **Study notes:** Validate reciprocal membership: each listed CPU should include `0` in its own `core_siblings_list`.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu0/topology/physical_package_id`
- **Purpose:** Fixture for socket/package placement of `cpu0`.
- **Important symbol/config:** `0` (CPU belongs to physical package/socket 0).
- **Dependencies:** Interacts with sibling-domain files and package IDs of other CPUs to define socket boundaries.
- **Integration role:** Supports tests for package detection and socket grouping in host topology discovery.
- **Risks:** If fixture package IDs are inconsistent across CPUs, downstream topology assertions become misleading.
- **Study notes:** Confirm all CPUs in `core_siblings_list` share `physical_package_id=0` in this dataset.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu0/topology/thread_siblings_list`
- **Purpose:** Fixture for SMT/hyperthread sibling set for `cpu0`.
- **Important symbol/config:** `0` (only itself listed as thread sibling).
- **Dependencies:** Should align with expected SMT behavior in the `linux-subcores2` fixture and peer CPU thread lists.
- **Integration role:** Verifies libvirt handling of single-entry thread sibling lists (no visible sibling thread).
- **Risks:** Code assuming at least two thread siblings on SMT-capable systems may mis-handle this case.
- **Study notes:** Compare with `thread_siblings_list` of other CPUs to determine whether SMT is disabled or topology is partitioned in this fixture.

