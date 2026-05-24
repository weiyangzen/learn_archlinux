# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu144/topology/thread_siblings_list

Source group: `group-031305-a67eee4d8d77`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu144/topology/core_id`

- **Purpose**: Captures Linux sysfs topology `core_id` for logical CPU `144` in a libvirt host CPU data fixture (`linux-subcores1`).
- **Important symbol/value**: `2280` (core identifier as exported by kernel topology).
- **Dependencies**: Read together with sibling/package files in the same CPU fixture directory; consumed by libvirt test logic that parses sysfs-like topology snapshots.
- **Integration role**: Helps validate libvirt’s CPU topology interpretation, especially nontrivial numbering schemes where `core_id` is large/non-contiguous.
- **Risks**: Tests may assume dense or small core IDs; this value can expose parser/normalization bugs.
- **Study notes**: `core_id` is not a global CPU index; it is a topology label and may look sparse/unexpected.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu144/topology/core_siblings_list`

- **Purpose**: Defines CPUs sharing the same physical core cluster/domain as CPU `144`.
- **Important symbol/value**: `120,128,136,144,152` (five logical CPUs in the same core-sibling set).
- **Dependencies**: Interpreted alongside `thread_siblings_list` and package/core IDs for consistency checks.
- **Integration role**: Exercises libvirt handling of subcore/SMT-like grouping where sibling count is not the common 1 or 2.
- **Risks**: Code paths hardcoded for pairwise SMT siblings may mis-handle this multi-member list.
- **Study notes**: Presence of 5 siblings suggests architecture/topology mode beyond standard x86 HT assumptions.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu144/topology/physical_package_id`

- **Purpose**: Records socket/package membership for CPU `144`.
- **Important symbol/value**: `17` (physical package/socket ID).
- **Dependencies**: Must align with other CPUs in same package and with sibling lists during topology reconstruction.
- **Integration role**: Supports validation of NUMA/socket-aware scheduling and host capability reporting in libvirt tests.
- **Risks**: If parser conflates package IDs with sequential socket indexes, sparse/high IDs may break mapping.
- **Study notes**: Package IDs from sysfs are identifiers, not guaranteed to be zero-based contiguous ranges.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu144/topology/thread_siblings_list`

- **Purpose**: Lists logical CPUs that are thread siblings of CPU `144` (same core hardware thread set).
- **Important symbol/value**: `144` only (singleton thread-sibling set).
- **Dependencies**: Contrasts with broader `core_siblings_list`; important for distinguishing thread-level vs core-level sharing.
- **Integration role**: Tests libvirt behavior when SMT is effectively absent/per-CPU singleton at thread-sibling granularity.
- **Risks**: Logic that assumes at least two thread siblings on SMT-capable systems may fail or misclassify topology.
- **Study notes**: Singleton thread sibling with multi-entry core siblings is a key edge pattern in this fixture.

