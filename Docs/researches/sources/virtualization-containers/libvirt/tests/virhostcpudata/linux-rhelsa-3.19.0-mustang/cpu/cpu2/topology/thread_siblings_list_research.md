# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu2/topology/thread_siblings_list

Source group: `group-031235-83204653dbfe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu2/topology/core_id`

- **Purpose**: Captures Linux CPU topology attribute for logical CPU2’s core index (from sysfs-style test fixture data).
- **Important symbol/config**: Value `2` means CPU2 is mapped to core ID 2 within its socket/package namespace.
- **Dependencies**: Interpreted together with `physical_package_id`, `thread_siblings_list`, and `core_siblings_list` in the same `cpu2/topology` directory.
- **Integration role**: Used by libvirt host CPU data parsing tests to validate topology discovery and stable mapping behavior.
- **Risks**: Core IDs are not always globally unique across packages; misreading scope can cause wrong vCPU pinning/topology assumptions.
- **Study notes**: Compare against sibling masks/lists to confirm whether SMT is present for this core (here it appears single-threaded for CPU2).

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu2/topology/core_siblings_list`

- **Purpose**: Encodes the set of logical CPUs sharing the same physical package/socket as CPU2.
- **Important symbol/config**: `0-7` indicates CPUs 0 through 7 are package siblings.
- **Dependencies**: Depends on kernel topology semantics for `core_siblings_list`; correlated with `physical_package_id=0`.
- **Integration role**: Lets libvirt tests verify package-level CPU grouping and NUMA/socket reporting logic.
- **Risks**: Range notation parsing bugs (`0-7`) can break sibling expansion; assumptions about contiguous CPU IDs may fail on other hosts.
- **Study notes**: This fixture models an 8-CPU socket view; useful baseline for validating parser behavior with compact ranges.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu2/topology/physical_package_id`

- **Purpose**: Records the socket/package ID for logical CPU2.
- **Important symbol/config**: Value `0` places CPU2 in package 0.
- **Dependencies**: Must align with `core_siblings_list` membership and per-CPU topology files across the fixture set.
- **Integration role**: Supports libvirt test assertions for socket enumeration and host CPU topology construction.
- **Risks**: Package IDs can be sparse/non-zero-based on real systems; overfitting tests to `0`-first assumptions can hide bugs.
- **Study notes**: Treat as package-local identity only; validate cross-CPU consistency when reviewing neighboring `cpu*/topology/physical_package_id`.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu2/topology/thread_siblings_list`

- **Purpose**: Defines logical CPUs that are SMT threads of the same core as CPU2.
- **Important symbol/config**: Value `2` means only CPU2 is in its thread-sibling set (no additional hyperthread pair shown).
- **Dependencies**: Interpreted with `core_id=2`; if SMT existed, list would typically include multiple logical CPUs.
- **Integration role**: Enables libvirt tests to confirm thread/core topology parsing, especially SMT detection.
- **Risks**: Misinterpreting singleton thread sibling lists could incorrectly infer disabled SMT vs. non-SMT hardware.
- **Study notes**: In this fixture, CPU2 appears as a single-thread core; contrast with other `cpu*/thread_siblings_list` entries to detect system-wide SMT pattern.

