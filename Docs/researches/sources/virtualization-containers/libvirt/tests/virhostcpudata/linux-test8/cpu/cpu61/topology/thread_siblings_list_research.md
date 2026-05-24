# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu61/topology/thread_siblings_list

Source group: `group-032145-4d1a4ad3f68f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu61/topology/core_id`
- **Purpose**: Captures Linux sysfs CPU topology value for logical CPU `61`, specifically its core identifier.
- **Important symbol/config**: Value is `7` (core ID within its package/NUMA/socket context, as exposed by kernel topology).
- **Dependencies**: Mirrors `/sys/devices/system/cpu/cpu61/topology/core_id` semantics; consumed by libvirt host CPU data test fixtures.
- **Integration role**: Used with sibling/package files to validate libvirt topology parsing and stable host CPU modeling in tests.
- **Risks**: Core IDs are not guaranteed globally unique across sockets; misinterpreting as global can cause incorrect topology assertions.
- **Study notes**: Interpret `core_id` only in combination with `physical_package_id` and sibling lists.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu61/topology/physical_package_id`
- **Purpose**: Records socket/package membership for logical CPU `61`.
- **Important symbol/config**: Value is `1` (CPU 61 belongs to physical package/socket 1).
- **Dependencies**: Follows Linux sysfs topology export (`physical_package_id`); used by libvirt test expectations.
- **Integration role**: Distinguishes same `core_id` values across sockets and helps reconstruct full CPU hierarchy during test runs.
- **Risks**: Platform/firmware quirks or hotplug can alter topology exposure; stale fixtures may fail on changed kernel behavior.
- **Study notes**: Combine with `core_id=7` to identify this as core 7 of socket 1 (not necessarily unique system-wide without socket key).

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu61/topology/thread_siblings_list`
- **Purpose**: Encodes SMT/hyperthread sibling logical CPUs for CPU `61`.
- **Important symbol/config**: Value is `57,61` (CPU 61 shares a physical core with CPU 57).
- **Dependencies**: Matches Linux sysfs `thread_siblings_list` format (CPU list grammar); parsed by libvirt topology test logic.
- **Integration role**: Verifies thread-level topology detection and pairing of logical CPUs on the same core.
- **Risks**: Parser bugs around list formats/ranges (`N-M`, comma lists) can break topology interpretation; SMT-off systems differ.
- **Study notes**: Cross-check with `core_id` to confirm both siblings should map to the same core within package 1.

