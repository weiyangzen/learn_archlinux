# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu80/topology/thread_siblings_list

Source group: `group-031404-b47b83aa31db`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu80/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology (`sysfs`) in libvirt host CPU data tests; identifies the core ID for logical CPU `80`.
- **Important symbols/configuration**: `core_id = 2088`.
- **Dependencies**: Interpreted together with sibling/package topology files under the same `cpu80/topology/` directory.
- **Integration role**: Helps test parsing/normalization of CPU core identity in `virhostcpudata` test inputs.
- **Risks**: Large/non-sequential IDs may break assumptions in code that expects compact or low-numbered core IDs.
- **Study notes**: Treat as data, not arithmetic; meaning comes from consistency with sibling/package mappings.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu80/topology/core_siblings_list`

- **Purpose**: Encodes CPUs sharing the same core-sibling domain for logical CPU `80`.
- **Important symbols/configuration**: `core_siblings_list = 80,88,96,104,112`.
- **Dependencies**: Must align with `thread_siblings_list`, `core_id`, and package-level topology for the same fixture set.
- **Integration role**: Validates libvirt handling of sibling masks/lists (likely SMT/subcore/topology parsing paths).
- **Risks**: Parser bugs around comma-separated lists, ordering, or assumptions that sibling sets are contiguous.
- **Study notes**: Single CPU appears in multiple sibling domains; distinguish “core siblings” vs “thread siblings” semantics.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu80/topology/physical_package_id`

- **Purpose**: Supplies socket/package membership for logical CPU `80`.
- **Important symbols/configuration**: `physical_package_id = 16`.
- **Dependencies**: Cross-checked with sibling and core identifiers across other CPUs in the same test dataset.
- **Integration role**: Supports test coverage for NUMA/socket/package-aware topology detection.
- **Risks**: Incorrect package mapping can cascade into wrong CPU grouping in scheduling/pinning logic.
- **Study notes**: Package ID is fixture-specific; do not assume zero-based or small package counts globally.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu80/topology/thread_siblings_list`

- **Purpose**: Defines thread-level siblings for logical CPU `80`.
- **Important symbols/configuration**: `thread_siblings_list = 80` (singleton).
- **Dependencies**: Interpreted with `core_siblings_list` to represent threading topology characteristics.
- **Integration role**: Exercises code paths where a CPU has no additional thread sibling (SMT width effectively 1 for this entry).
- **Risks**: Code may incorrectly assume multi-entry thread sibling lists; singleton handling must be correct.
- **Study notes**: Useful edge case fixture for distinguishing no-SMT vs SMT-present behavior in parsing logic.

