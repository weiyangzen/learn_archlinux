# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu152/topology/thread_siblings_list

Source group: `group-031680-5d6644a56a5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu152/topology/core_id`

- **Purpose**: Captures Linux CPU topology attribute `core_id` for logical CPU 152 in a libvirt host CPU data fixture.
- **Important symbol/value**: `2288`  
  - This is the kernel-reported core identifier, used as a stable grouping key with package/socket context.
- **Dependencies**: Mirrors `/sys/devices/system/cpu/cpu152/topology/core_id` semantics from Linux sysfs.
- **Integration role**: Used by libvirt topology parsing tests to validate host CPU discovery logic (especially grouping of threads into cores under subcore scenarios).
- **Risks**:
  - `core_id` uniqueness is typically meaningful only within a package/NUMA/socket context; misinterpreting it globally can cause wrong topology modeling.
  - Fixture drift vs kernel behavior can break tests if parser assumptions change.
- **Study notes**:
  - Compare with `physical_package_id` and sibling lists to confirm how libvirt reconstructs core/thread hierarchy from partial sysfs fields.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu152/topology/core_siblings_list`

- **Purpose**: Encodes CPUs sharing higher-level core/package locality with CPU 152.
- **Important symbol/value**: `128,136,152-159`
  - A non-contiguous list indicates topology complexity (likely SMT + subcore/socket partition behavior).
- **Dependencies**: Linux sysfs formatting for `core_siblings_list` (cpulist syntax with commas and ranges).
- **Integration role**: Exercises libvirt cpulist parsing and topology set construction; verifies handling of sparse + ranged entries.
- **Risks**:
  - Parser bugs around mixed singleton/range syntax can produce incorrect affinity masks.
  - Assumptions that sibling sets are contiguous would fail on this data.
- **Study notes**:
  - Contrast with `thread_siblings_list` (`152-159`) to separate “same core threads” from broader sibling domains.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu152/topology/physical_package_id`

- **Purpose**: Records socket/package membership for logical CPU 152.
- **Important symbol/value**: `17`
  - Indicates CPU 152 belongs to physical package 17 in this synthetic/collected host snapshot.
- **Dependencies**: Linux sysfs `physical_package_id` contract.
- **Integration role**: Critical for libvirt’s host topology model (socket-level grouping and vCPU placement decisions in tests).
- **Risks**:
  - If code assumes low/small package IDs, large IDs (like 17) may expose indexing or map-key issues.
  - Incorrect package/core correlation can distort presented topology to upper layers.
- **Study notes**:
  - Validate whether other CPUs sharing `core_siblings_list` also map to package 17, confirming dataset consistency.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu152/topology/thread_siblings_list`

- **Purpose**: Defines SMT thread siblings for logical CPU 152 (same physical core context as kernel reports).
- **Important symbol/value**: `152-159`
  - Suggests an 8-way sibling set for this core in the fixture.
- **Dependencies**: Linux sysfs `thread_siblings_list` cpulist encoding.
- **Integration role**: Used to verify libvirt interpretation of thread-level topology and hyperthread/subthread relationships.
- **Risks**:
  - Hardcoded assumptions of 2-way SMT in consumers/tests would fail on wider sibling sets.
  - Misreading range boundaries can under/over-count threads per core.
- **Study notes**:
  - This file is the strongest signal for per-core thread multiplicity; pair with `core_id` to test grouping correctness in parser logic.

