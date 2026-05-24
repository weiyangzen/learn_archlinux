# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/topology/thread_siblings_list

Source group: `group-029896-8886442c7711`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology (`sysfs`) used by libvirt `vircaps2xml` test data.
- **Important symbol/config**: `core_id = 2` for logical CPU `cpu6`.
- **Dependencies**: Interpreted together with `thread_siblings_list`, `core_siblings_list`, and `physical_package_id` in the same fixture tree.
- **Integration role**: Helps libvirt reconstruct socket/core/thread hierarchy when converting host capabilities to XML.
- **Risks**: If `core_id` is inconsistent with sibling masks, tests may encode an impossible topology and hide parser bugs.
- **Study notes**: Here, `cpu6` maps to core index `2` (core numbering is per package, not globally unique across sockets).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/topology/core_siblings_list`

- **Purpose**: Declares CPUs in the same physical package (socket) as `cpu6`.
- **Important symbol/config**: `core_siblings_list = 0-7`.
- **Dependencies**: Must align with `physical_package_id` and per-CPU topology files for CPUs `0..7`.
- **Integration role**: Used by topology/caches logic to infer package-wide relationships in generated capabilities XML.
- **Risks**: Range syntax parsing (`0-7`) is a key edge; mismatch with package IDs can break socket detection logic.
- **Study notes**: This fixture models one socket containing eight logical CPUs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/topology/physical_package_id`

- **Purpose**: Socket identifier for `cpu6` in the sysfs topology fixture.
- **Important symbol/config**: `physical_package_id = 0`.
- **Dependencies**: Should be consistent with `core_siblings_list` membership and other CPUs in the same package.
- **Integration role**: Drives socket grouping in libvirt capability generation and related cache/topology assertions.
- **Risks**: Wrong package ID can silently distort NUMA/socket representation in expected XML.
- **Study notes**: Package ID `0` indicates `cpu6` belongs to socket 0 in this test dataset.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu6/topology/thread_siblings_list`

- **Purpose**: SMT/Hyper-Threading sibling set for `cpu6`.
- **Important symbol/config**: `thread_siblings_list = 2,6`.
- **Dependencies**: Should match shared `core_id` values and expected SMT width for this fixture.
- **Integration role**: Enables libvirt to identify threads per core when forming CPU topology in capabilities XML.
- **Risks**: Incorrect sibling pairing can produce wrong threads-per-core values and invalidate cache-sharing assumptions.
- **Study notes**: This implies `cpu6` and `cpu2` are two hardware threads of the same core (core id `2`).

