# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu11/topology/thread_siblings_list

Source group: `group-032035-b88a47822643`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu11/topology/core_id`

- **Purpose**: Test-fixture input mirroring Linux sysfs CPU topology for `cpu11`; provides that logical CPU’s core identifier.
- **Important symbol/configuration**: Value is `2` (core ID within its package/node naming scheme).
- **Dependencies**: Consumed with sibling topology files under the same `cpu11/topology/` directory (especially `thread_siblings_list` and `physical_package_id`) by libvirt host CPU data tests.
- **Integration role**: Helps validate libvirt parsing/modeling of host CPU topology from Linux-like data trees.
- **Risks**: If mismatched against sibling files, tests may represent an impossible topology and cause misleading pass/fail behavior.
- **Study notes**: `core_id` is typically not globally unique across sockets; interpret alongside `physical_package_id`.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu11/topology/physical_package_id`

- **Purpose**: Fixture value for CPU package/socket membership of `cpu11`.
- **Important symbol/configuration**: Value is `3` (socket/package ID).
- **Dependencies**: Must be coherent with per-CPU topology values in this dataset (`core_id`, sibling masks/lists, other CPUs in `linux-test8`).
- **Integration role**: Enables tests to verify socket-aware topology handling (NUMA/package grouping logic paths).
- **Risks**: Inconsistent package IDs across related fixture CPUs can break intended SMT/core/package relationships in tests.
- **Study notes**: Package IDs are platform/kernel-reported identifiers, not guaranteed to be contiguous in all real systems (fixture design should stay internally consistent).

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu11/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT/hyperthread sibling relationship of logical CPU `11`.
- **Important symbol/configuration**: Value `11,15` indicates CPUs 11 and 15 share a physical core/thread-sibling set.
- **Dependencies**: Should align with sibling CPU entries (e.g., `cpu15` should reciprocally include `11`) and with `core_id`/package mapping.
- **Integration role**: Used to validate libvirt’s thread topology parsing and vCPU placement/host capability modeling assumptions.
- **Risks**: Non-reciprocal or contradictory sibling lists can create subtle test false negatives/positives in topology-sensitive code.
- **Study notes**: This field is a kernel-formatted list (human-readable counterpart to sibling bitmasks in other sysfs files).

