# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu157/topology/thread_siblings_list

Source group: `group-031690-90831f36f41e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu157/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology (`core_id`) for logical CPU `157` in a libvirt host-CPU-data test dataset.
- **Important symbol/config**: `2288` (kernel-exported core identifier for this logical CPU).
- **Dependencies**: Consumed with sibling/package files under the same `cpu157/topology/` directory; parsed by libvirt test code that emulates reading `/sys/devices/system/cpu/.../topology/*`.
- **Integration role**: Helps validate libvirt’s CPU topology parsing/mapping logic, especially in the `linux-subcores3` scenario.
- **Risks**: `core_id` semantics are platform/kernel dependent and not globally contiguous; tests must treat it as an opaque identifier.
- **Study notes**: Correlate with `thread_siblings_list` and `core_siblings_list` to distinguish per-core threading vs broader core-group relationships.

---

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu157/topology/core_siblings_list`

- **Purpose**: Fixture for the CPU mask/list of CPUs considered core siblings at package/cluster scope for CPU `157`.
- **Important symbol/config**: `128,136,152-159`.
- **Dependencies**: Interpreted alongside `physical_package_id` and `thread_siblings_list`; relies on Linux list syntax parsing (`n,m,x-y`).
- **Integration role**: Exercises libvirt logic that expands/parses sibling ranges and associates CPUs into shared-topology groups.
- **Risks**: Parsing errors around mixed singletons and ranges can misclassify topology; assumptions that siblings are contiguous would break here.
- **Study notes**: Compare this broader set to the narrower `thread_siblings_list` to understand hierarchy boundaries in the test data.

---

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu157/topology/physical_package_id`

- **Purpose**: Fixture for socket/package identifier of logical CPU `157`.
- **Important symbol/config**: `17`.
- **Dependencies**: Combined with sibling/core IDs across other CPUs to build package-level topology in tests.
- **Integration role**: Validates package grouping and NUMA/topology reporting paths in libvirt host CPU discovery.
- **Risks**: Package IDs are hardware-derived labels, not guaranteed small/continuous; code must not assume zero-based dense indexing.
- **Study notes**: Use with other `cpu*/topology/physical_package_id` files in this dataset to map all CPUs belonging to package `17`.

---

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu157/topology/thread_siblings_list`

- **Purpose**: Fixture for thread-level siblings (SMT peers) for CPU `157`.
- **Important symbol/config**: `152-159`.
- **Dependencies**: Must be read with `core_id`; parsed with Linux CPU list parser shared by test/runtime code.
- **Integration role**: Ensures libvirt correctly detects SMT sibling sets and does not conflate them with wider core/package siblings.
- **Risks**: If parser/rules treat this as identical to `core_siblings_list`, thread topology becomes overstated.
- **Study notes**: This range being a subset of `core_siblings_list` is a key topology signal in this fixture; useful for checking sibling-set containment invariants.

