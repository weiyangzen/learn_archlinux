# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu154/topology/thread_siblings_list

Source group: `group-031684-2849b9fc982d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu154/topology/core_id`
- **Purpose**: Captures the Linux-reported core identifier for logical CPU `154` in a libvirt host CPU topology fixture.
- **Important symbol/config**: Value is `2288`, which is a platform-specific core ID (not necessarily contiguous or small).
- **Dependencies**: Derived from kernel sysfs topology export (`/sys/devices/system/cpu/cpu154/topology/core_id`).
- **Integration role**: Used by libvirt test data to validate topology parsing/grouping logic against real host snapshots.
- **Risks**: Core IDs are architecture-dependent; code that assumes dense/low core IDs can break on fixtures like this.
- **Study notes**: Treat `core_id` as an opaque identifier for equivalence/grouping, not for arithmetic indexing.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu154/topology/core_siblings_list`
- **Purpose**: Defines CPUs considered in the same package-level sibling domain as CPU `154`.
- **Important symbol/config**: `128,136,152-159`.
- **Dependencies**: Kernel-generated cpulist format from sysfs.
- **Integration role**: Exercises libvirt cpulist parsing and package/domain affinity handling in tests.
- **Risks**: Non-contiguous lists can expose parser bugs (range expansion, ordering, deduplication assumptions).
- **Study notes**: Presence of both singles (`128`, `136`) and range (`152-159`) makes this a useful edge-case fixture.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu154/topology/physical_package_id`
- **Purpose**: Records socket/package ID for CPU `154`.
- **Important symbol/config**: Value `17`.
- **Dependencies**: Sysfs topology export for physical package mapping.
- **Integration role**: Supports validation of libvirt’s socket/package topology reconstruction.
- **Risks**: Package IDs may be sparse/non-zero-based; logic assuming `0..N-1` can misclassify sockets.
- **Study notes**: Combine with sibling lists to verify package-level grouping consistency.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu154/topology/thread_siblings_list`
- **Purpose**: Declares SMT thread siblings for CPU `154` (same core/thread group).
- **Important symbol/config**: `152-159`.
- **Dependencies**: Kernel thread topology exposure via sysfs cpulist.
- **Integration role**: Critical for validating how libvirt identifies per-core SMT sets and pinning-affinity units.
- **Risks**: Large sibling groups (8-way here) can reveal assumptions of SMT2/SMT4 in scheduler or parser code.
- **Study notes**: CPU `154` falls inside `152-159`, confirming membership in that thread sibling set; compare with `core_siblings_list` to distinguish core-level vs package-level affinity domains.

