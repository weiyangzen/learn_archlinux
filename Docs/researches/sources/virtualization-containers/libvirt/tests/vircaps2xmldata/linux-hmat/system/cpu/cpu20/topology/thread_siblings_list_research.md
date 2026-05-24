# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu20/topology/thread_siblings_list

Source group: `group-029974-fa9448134f20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu20/topology/core_id`

- **Purpose**: Fixture value emulating Linux sysfs `core_id` for logical CPU `cpu20` in libvirt `vircaps2xml` HMAT test input.
- **Important symbol/config**: Value is `0`, meaning this logical CPU is mapped to core index 0 (within its package/die scope as interpreted by kernel topology).
- **Dependencies**: Consumed with sibling topology files (`die_id`, `physical_package_id`, `thread_siblings_list`) during capability parsing.
- **Integration role**: Helps libvirt reconstruct host CPU topology from mocked `/sys/devices/system/cpu/...` data and validate deterministic XML generation.
- **Risks**: If inconsistent with sibling files, tests may pass/fail for the wrong reason (topology mismatch vs parser bug).
- **Study notes**: `core_id` is not globally unique across all sockets; it must be read in context with package/die identifiers.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu20/topology/die_id`

- **Purpose**: Fixture for Linux sysfs die-level topology of `cpu20`.
- **Important symbol/config**: Value `0` indicates die 0.
- **Dependencies**: Interpreted alongside `physical_package_id` and `core_id` to model hierarchical CPU placement.
- **Integration role**: Supports HMAT/capabilities test coverage where libvirt must parse modern topology dimensions (including die).
- **Risks**: Die semantics vary by architecture/kernel support; fixture assumptions can become stale if parser behavior changes.
- **Study notes**: In single-die-per-socket setups this often stays `0`, so test uniqueness comes mainly from package/thread mapping.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu20/topology/physical_package_id`

- **Purpose**: Fixture representing socket/package assignment for logical CPU `20`.
- **Important symbol/config**: Value `20` maps this CPU to physical package 20 in the synthetic topology.
- **Dependencies**: Must align with other per-CPU topology fixtures across the dataset to produce coherent multi-socket structure.
- **Integration role**: Drives libvirt’s socket counting and placement in generated capabilities XML.
- **Risks**: High package index with single-thread/core values can look unusual; accidental edits can silently alter expected socket topology.
- **Study notes**: This value is central for socket-level grouping; verify cross-file consistency when debugging topology-related test diffs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu20/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT sibling list of logical CPU `20`.
- **Important symbol/config**: Value `20` means CPU 20 has no other listed thread sibling (single-threaded core in this fixture).
- **Dependencies**: Should be consistent with `core_id` and any corresponding sibling masks/lists in other CPU directories.
- **Integration role**: Affects how libvirt infers thread count per core when converting caps data to XML.
- **Risks**: If sibling list format/value diverges from kernel conventions expected by parser, tests may misrepresent SMT behavior.
- **Study notes**: Single-entry sibling lists are useful fixtures for non-SMT paths; compare with multi-entry sibling fixtures elsewhere for contrast.

