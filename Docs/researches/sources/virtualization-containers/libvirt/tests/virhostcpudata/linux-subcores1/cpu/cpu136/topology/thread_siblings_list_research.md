# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu136/topology/thread_siblings_list

Source group: `group-031295-7eddc9b3bfc6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu136/topology/core_id`

- **Purpose**: Captures Linux CPU topology attribute `core_id` for logical CPU `136` in a libvirt host-CPU test fixture.
- **Important value**: `2272` (the core identifier as exposed by sysfs).
- **Dependencies**: Read alongside sibling/package topology files under the same `cpu136/topology/` directory.
- **Integration role**: Used by libvirt test data parsing/normalization to validate host topology discovery behavior.
- **Risks**:  
  - Highly host-specific numeric ID; assumptions about contiguous/small IDs would break on this fixture.  
  - Misinterpreting `core_id` as globally unique across packages can cause grouping errors.
- **Study notes**: Compare with `physical_package_id` and sibling lists to understand how libvirt reconstructs socket/core/thread relationships.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu136/topology/core_siblings_list`

- **Purpose**: Records CPUs sharing the same core-level sibling domain as CPU `136`.
- **Important value**: `120,128,136,144,152`.
- **Dependencies**: Correlates with kernel topology export semantics (`core_siblings_list`) and neighboring CPU entries in this dataset.
- **Integration role**: Drives test expectations for core-domain grouping and affinity/topology mapping logic.
- **Risks**:  
  - Non-binary sibling set (5 entries) can expose parser assumptions expecting pairs.  
  - Ordering/format assumptions (CSV string) may cause fragile tests if parsing is strict.
- **Study notes**: This indicates subcore/SMT-like grouping behavior distinct from simple 1:1 thread pairing.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu136/topology/physical_package_id`

- **Purpose**: Stores socket/package identifier for CPU `136`.
- **Important value**: `17`.
- **Dependencies**: Interpreted with `core_id` and sibling lists to build full hierarchy.
- **Integration role**: Validates libvirt’s socket detection and package-level CPU grouping in host capability logic.
- **Risks**:  
  - Package IDs are platform-specific and may be sparse/non-zero-based.  
  - Incorrectly assuming one package per small ID range can misclassify topology.
- **Study notes**: Confirms CPU `136` belongs to package/socket `17`; check other CPUs for cross-package grouping behavior.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu136/topology/thread_siblings_list`

- **Purpose**: Captures thread-level sibling list for CPU `136`.
- **Important value**: `136` (only itself listed).
- **Dependencies**: Must be interpreted together with `core_siblings_list` to distinguish thread vs broader core-domain relationships.
- **Integration role**: Test signal for cases where thread siblings are singleton despite larger core sibling domain.
- **Risks**:  
  - Code that assumes SMT pairs (or >1 thread sibling) may fail on this fixture.  
  - Confusing `thread_siblings_list` with `core_siblings_list` can produce wrong vCPU pinning/topology models.
- **Study notes**: Indicates no additional hardware thread sibling exposed for this logical CPU in this dataset.

