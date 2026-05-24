# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu29/topology/thread_siblings_list

Source group: `group-032073-2dea830582cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu29/topology/core_id`
- **Purpose:** Test fixture value mirroring Linux sysfs `core_id` for logical CPU `cpu29`.
- **Important symbol/config:** Value is `7`, meaning this logical CPU is assigned to core ID 7 (within its package/NUMA topology context).
- **Dependencies:** Consumed by libvirt host-CPU topology parsing logic in `virhostcpudata` tests; interpreted together with package and sibling metadata.
- **Integration role:** Helps validate that libvirt reconstructs per-core grouping correctly from per-CPU topology files.
- **Risks:** Core IDs are only meaningful combined with package/socket context; using `core_id` alone can cause wrong cross-socket merges.
- **Study notes:** Compare with sibling and package files for the same CPU to confirm expected SMT/core mapping behavior.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu29/topology/physical_package_id`
- **Purpose:** Fixture for Linux sysfs `physical_package_id` of `cpu29`.
- **Important symbol/config:** Value is `1`, indicating CPU 29 belongs to physical package/socket 1.
- **Dependencies:** Used with `core_id` and sibling lists to build full socket/core/thread topology in tests.
- **Integration role:** Ensures libvirt distinguishes sockets correctly when deriving host CPU layout.
- **Risks:** If package IDs are parsed as global ordering assumptions rather than identifiers, topology reporting can be unstable across platforms.
- **Study notes:** Validate consistency: CPUs sharing package `1` should form a coherent socket set in the same dataset.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu29/topology/thread_siblings_list`
- **Purpose:** Fixture for Linux sysfs `thread_siblings_list` for `cpu29`.
- **Important symbol/config:** Value `25,29` indicates SMT siblings (two logical CPUs sharing one physical core).
- **Dependencies:** Parsed by CPU mask/list handling logic; cross-checked with `core_id=7` and `physical_package_id=1`.
- **Integration role:** Verifies libvirt correctly detects hyperthread pairs and thread topology presentation.
- **Risks:** Parser bugs around list/range formats can silently mis-detect SMT; this case is a simple comma pair, so edge formats are not exercised here.
- **Study notes:** Confirm reciprocal sibling entry exists in `cpu25` data; asymmetry would signal fixture or parser inconsistency.

