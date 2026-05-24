# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu72/topology/thread_siblings_list

Source group: `group-031575-6e097afccd9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu72/topology/core_id`

- **Purpose**: Captures Linux sysfs topology value for logical CPU `72`’s core ID in a libvirt host-CPU-data test fixture.
- **Important symbol/config**: Value is `232` (core identifier as exposed by kernel topology).
- **Dependencies**: Read alongside sibling topology files under the same `cpu72/topology/` directory (`core_siblings_list`, `thread_siblings_list`, `physical_package_id`) to reconstruct placement.
- **Integration role**: Used by libvirt test inputs that validate CPU-topology parsing/normalization for the `linux-subcores2` scenario.
- **Risks**: Core IDs are platform/kernel-dependent and non-contiguous; assuming dense numbering would break parsing logic.
- **Study notes**: Treat `core_id` as an opaque topology label, not as an index with arithmetic meaning.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu72/topology/core_siblings_list`

- **Purpose**: Defines CPUs sharing the same core-sibling domain (typically same socket/package-level sharing domain in Linux topology masks/lists).
- **Important symbol/config**: `40,48,56,72`.
- **Dependencies**: Interpreted together with `physical_package_id=1` and per-CPU topology entries for CPUs 40/48/56/72.
- **Integration role**: Helps test libvirt’s handling of sibling-set parsing and grouping behavior for non-trivial subcore layouts.
- **Risks**: Misinterpreting this as SMT thread siblings (instead of broader core siblings domain) can produce wrong topology models.
- **Study notes**: Compare with `thread_siblings_list` to distinguish SMT width vs broader sibling domain.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu72/topology/physical_package_id`

- **Purpose**: Records socket/package identifier for logical CPU `72`.
- **Important symbol/config**: Value `1` (CPU belongs to package/socket 1).
- **Dependencies**: Cross-check with sibling lists and other CPUs’ `physical_package_id` values in this fixture.
- **Integration role**: Supports tests that verify package-level grouping and NUMA/socket-aware topology construction.
- **Risks**: Package IDs are not guaranteed to start at 0 or be contiguous across systems; hardcoded assumptions may fail.
- **Study notes**: Use as categorical grouping key only.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu72/topology/thread_siblings_list`

- **Purpose**: Captures SMT thread sibling set for logical CPU `72`.
- **Important symbol/config**: Value `72` only (no additional SMT sibling listed).
- **Dependencies**: Must be contrasted with `core_siblings_list` to infer SMT behavior for this CPU.
- **Integration role**: Exercises libvirt parser behavior for single-entry thread sibling lists (SMT disabled/absent for this logical CPU view).
- **Risks**: Assuming multi-threaded cores by default could mis-detect SMT topology in tests.
- **Study notes**: Single-value thread sibling list is an important edge case for topology detection logic.

