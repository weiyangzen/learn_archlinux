# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu23/topology/physical_package_id

Source group: `group-032011-847d515d2873`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu23/topology/core_id`

- **Purpose**: Test fixture value representing Linux sysfs `core_id` for logical CPU `cpu23` in the `linux-test7` host snapshot.
- **Important symbols/configuration**:  
  - Raw value: `5`  
  - Meaning: logical CPU 23 is mapped to core ID 5 (ID is package-local in typical Linux topology reporting).
- **Dependencies**: Consumed by libvirt test code that reads/parses host CPU topology data from fixture trees mirroring `/sys/devices/system/cpu/...`.
- **Integration role**: Contributes to reconstruction of CPU topology (thread/core/socket relationships) during `virhostcpudata` test execution; must be consistent with sibling topology fields for `cpu23`.
- **Risks**:  
  - Misinterpreting `core_id` as globally unique across sockets/packages.  
  - Fixture drift if other topology files (`thread_siblings*`, `die_id`, etc.) are changed without updating this value.
- **Study notes**: Validate this value jointly with `physical_package_id` and sibling masks to confirm expected SMT/core grouping logic in parser behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu23/topology/physical_package_id`

- **Purpose**: Test fixture value representing Linux sysfs `physical_package_id` (socket/package index) for logical CPU `cpu23`.
- **Important symbols/configuration**:  
  - Raw value: `1`  
  - Meaning: CPU 23 belongs to physical package/socket 1.
- **Dependencies**: Used by the same libvirt host-CPU-data parsing tests that consume topology files under this fixture hierarchy.
- **Integration role**: Provides socket-level placement needed for topology assembly and correctness checks (e.g., per-socket core counts, NUMA/socket mapping assumptions in tests).
- **Risks**:  
  - Assuming package IDs are contiguous or stable across systems.  
  - Inconsistency with other CPUs in package 1 can cause subtle parser/test expectation mismatches.
- **Study notes**: Cross-check all `cpu*/topology/physical_package_id` entries in `linux-test7` to verify socket partitioning, then confirm `cpu23`’s `core_id=5` fits expected per-socket core layout.

