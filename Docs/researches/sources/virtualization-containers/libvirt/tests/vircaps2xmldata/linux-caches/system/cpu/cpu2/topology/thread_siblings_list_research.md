# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/topology/thread_siblings_list

Source group: `group-029876-37083ac4529d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/topology/core_id`

- **Purpose**: Fixture value for Linux sysfs CPU topology, used by libvirt `vircaps2xml` tests to emulate `cpu2`’s core index.
- **Important symbol/value**: `2` (logical core ID within package topology namespace).
- **Dependencies**: Consumed with sibling/package topology files under the same `cpu2/topology/` directory.
- **Integration role**: Helps test capability XML generation logic that groups threads by core and socket.
- **Risks**: If inconsistent with `thread_siblings_list` or other CPUs’ `core_id`, topology reconstruction in tests can become invalid or misleading.
- **Study notes**: In Linux topology fixtures, `core_id` is local to package and must be interpreted alongside package and sibling masks.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/topology/core_siblings_list`

- **Purpose**: Defines all logical CPUs in the same physical package as `cpu2`.
- **Important symbol/value**: `0-7` (socket-wide sibling set).
- **Dependencies**: Must align with `physical_package_id` and corresponding files for CPUs `0..7`.
- **Integration role**: Enables test validation of socket/package boundaries during caps-to-XML conversion.
- **Risks**: Wrong range can cause false NUMA/socket topology in generated XML and hide parsing bugs.
- **Study notes**: `core_siblings_list` is package-level (not per-core SMT), so broader than `thread_siblings_list`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/topology/physical_package_id`

- **Purpose**: Indicates socket/package assignment for `cpu2` in fixture topology.
- **Important symbol/value**: `0` (CPU belongs to package/socket 0).
- **Dependencies**: Should match package-level sibling set (`0-7`) and peer CPUs’ package IDs.
- **Integration role**: Feeds socket grouping logic in libvirt CPU capability modeling.
- **Risks**: Mismatch with sibling lists creates contradictory topology data, reducing test reliability.
- **Study notes**: Package ID is a key anchor for multi-socket emulation; here it represents a single-socket test segment.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/topology/thread_siblings_list`

- **Purpose**: Captures SMT/hyperthread relationship for `cpu2`.
- **Important symbol/value**: `2,6` (two hardware threads on same core: logical CPUs 2 and 6).
- **Dependencies**: Must be coherent with `core_id=2` and corresponding `cpu6` topology files.
- **Integration role**: Used to test libvirt’s detection of per-core thread pairs when generating capability XML.
- **Risks**: Incorrect sibling pairing can break thread/core mapping tests and mask SMT handling regressions.
- **Study notes**: This is core-local sibling data; compare with package-wide `core_siblings_list` to distinguish SMT vs socket scope.

