# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu32/topology/thread_siblings_list

Source group: `group-032081-9e817083f6d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu32/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology in libvirt tests; indicates logical CPU `32` belongs to core ID `0`.
- **Important symbols/config**: Single scalar `0` (core identifier as exposed by sysfs-style topology files).
- **Dependencies**: Consumed by libvirt test code that parses per-CPU topology under `.../cpu/<id>/topology/*` (sysfs emulation in test data).
- **Integration role**: Helps reconstruct CPU → core mapping for host CPU discovery logic (`virhostcpudata` test suite).
- **Risks**: If inconsistent with sibling/package files, tests may validate an impossible topology or hide parser bugs.
- **Study notes**: Verify cross-file coherence for CPU32: `core_id=0`, `physical_package_id=0`, and siblings `32,36` implies SMT pair on same core/socket.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu32/topology/physical_package_id`

- **Purpose**: Fixture value indicating socket/package membership for logical CPU `32`.
- **Important symbols/config**: Single scalar `0` (package/socket ID).
- **Dependencies**: Used alongside `core_id` and sibling masks/lists by topology parsing logic in tests.
- **Integration role**: Contributes to host NUMA/socket/core layout reconstruction used by capability detection and scheduling-related logic.
- **Risks**: Wrong package ID can skew socket counts and placement assumptions in tests.
- **Study notes**: Check that other CPUs in this fixture expected to share socket `0` are aligned; mismatches often surface as off-by-one socket/core assertions.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu32/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT sibling relationship of logical CPU `32`.
- **Important symbols/config**: `32,36` (CPU32 shares a core with CPU36).
- **Dependencies**: Parsed with `core_id` and possible `thread_siblings` mask equivalents in the same dataset.
- **Integration role**: Validates thread-level topology detection (hyperthread pairing) in libvirt host CPU data handling.
- **Risks**: Asymmetric or inconsistent sibling lists across paired CPUs can produce non-deterministic test failures or mask normalization bugs.
- **Study notes**: Confirm reciprocal entry exists for CPU36 (should include `32,36` or equivalent ordering) and that it matches `core_id` grouping.

