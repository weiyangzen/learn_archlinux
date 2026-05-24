# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu72/topology/thread_siblings_list

Source group: `group-031393-8b8735a3e405`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu72/topology/core_id`
- **Purpose**: Test fixture value mirroring Linux sysfs `core_id` for logical CPU `72`.
- **Important symbol/config**: `232` is the core identifier as seen by the kernel topology layer.
- **Dependencies**: Interpreted together with sibling/package topology files in the same `cpu72/topology` directory.
- **Integration role**: Used by libvirt host CPU data tests to validate topology parsing and guest/host CPU modeling logic.
- **Risks**: `core_id` uniqueness rules vary by architecture/platform; tests can become brittle if assumptions are overly global.
- **Study notes**: Treat as opaque topology metadata, not as a sequential CPU index.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu72/topology/core_siblings_list`
- **Purpose**: Encodes CPUs considered in the same core-sibling domain for CPU `72`.
- **Important symbol/config**: `40,48,56,64,72` (comma-separated CPU list).
- **Dependencies**: Must be consistent with fixture-wide CPU numbering and with package/thread sibling files.
- **Integration role**: Exercises libvirt parsing of sibling masks/lists and topology grouping behavior.
- **Risks**: Format-sensitive parsing (`list` syntax vs bitmask files in other contexts); mismatch with other topology files can invalidate test intent.
- **Study notes**: The list size/pattern is key for subcore/topology scenarios; compare against neighboring CPU fixtures for symmetry.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu72/topology/physical_package_id`
- **Purpose**: Provides socket/package assignment for CPU `72`.
- **Important symbol/config**: `1` indicates package/socket ID.
- **Dependencies**: Coupled with package IDs of other CPUs in this dataset.
- **Integration role**: Validates libvirt mapping of logical CPUs to physical sockets in host capability discovery.
- **Risks**: Package IDs are platform-specific and not guaranteed to start at zero or be contiguous.
- **Study notes**: Use this with sibling/core IDs to reconstruct hierarchical topology (package -> core group -> thread).

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu72/topology/thread_siblings_list`
- **Purpose**: Captures SMT thread-sibling set for logical CPU `72`.
- **Important symbol/config**: `72` (singleton list), implying no additional SMT sibling exposed for this CPU in this fixture.
- **Dependencies**: Should align with `core_siblings_list` and broader fixture assumptions about SMT/subcore behavior.
- **Integration role**: Tests libvirt behavior when thread sibling set is singular (e.g., SMT disabled/absent or topology represented without pair).
- **Risks**: Misinterpreting singleton thread siblings as topology corruption rather than a valid non-SMT case.
- **Study notes**: Important edge case for scheduler/pinning logic that may otherwise assume at least two hardware threads per core.

