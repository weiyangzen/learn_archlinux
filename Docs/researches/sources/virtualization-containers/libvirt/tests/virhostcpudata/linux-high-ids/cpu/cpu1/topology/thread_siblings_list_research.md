# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu1/topology/thread_siblings_list

Source group: `group-031176-92029aa810df`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu1/topology/core_id`

- **Purpose**: Fixture value for Linux sysfs topology in the `high-ids` test case; models CPU1 belonging to a **high-numbered core**.
- **Important symbols/configuration**: `2047` (core ID). This is intentionally non-small.
- **Dependencies**: Read via `virHostCPUGetCore()` (`src/util/virhostcpu.c`), then used in `virHostCPUParseNode()` to build per-socket core bitmaps/counts.
- **Integration role**: Helps validate that host-topology parsing handles large core IDs without assuming compact/low numeric IDs.
- **Risks**: If parser code ever assumes dense small IDs, this fixture should expose bitmap sizing/indexing bugs.
- **Study notes**: In this dataset, CPU0 and CPU1 share `core_id=2047`, matching `thread_siblings_list=0-1` (SMT pair).

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu1/topology/core_siblings_list`

- **Purpose**: Sysfs-style sibling mask for CPUs sharing the same package-level core group as CPU1.
- **Important symbols/configuration**: `0-3`.
- **Dependencies**: No direct consumer found in current libvirt host CPU parser paths (`virhostcpu.c` primarily uses `physical_package_id`, `core_id`, `thread_siblings_list`).
- **Integration role**: Part of realistic topology fixture completeness; may support future parsing logic or cross-check expectations.
- **Risks**: Because it appears unused today, regressions tied specifically to this file may go undetected unless new code starts consuming it.
- **Study notes**: Even if currently unused, keeping it coherent with other topology fields prevents misleading fixture semantics.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu1/topology/physical_package_id`

- **Purpose**: Fixture package/socket ID for CPU1 in the high-ID scenario.
- **Important symbols/configuration**: `2047` (socket/package ID).
- **Dependencies**: Read via `virHostCPUGetSocket()`; then `virHostCPUParseNode()` remaps raw socket IDs to compact internal indices using a hash map.
- **Integration role**: Directly stress-tests handling of very large socket IDs while expected output remains normalized (`Sockets: 2` in `linux-aarch64-high-ids.expected`).
- **Risks**: Any future change that uses raw socket ID as array index without remapping could break on this fixture.
- **Study notes**: This is a key value for validating the “high IDs but small real topology” behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu1/topology/thread_siblings_list`

- **Purpose**: Fixture SMT/thread sibling mask for CPU1.
- **Important symbols/configuration**: `0-1` (CPU1 is sibling-thread with CPU0).
- **Dependencies**: Read by `virHostCPUGetSiblingsList()` and counted by `virHostCPUCountThreadSiblings()`; contributes to `threads` result in `virHostCPUParseNode()`.
- **Integration role**: Drives computed thread count; supports expected topology summary (`Threads: 2`).
- **Risks**: Inconsistent sibling masks across CPUs can skew thread-count inference (max sibling count logic).
- **Study notes**: Together with shared `core_id=2047`, this encodes a 2-thread core pair and is central to topology consistency in the fixture.

