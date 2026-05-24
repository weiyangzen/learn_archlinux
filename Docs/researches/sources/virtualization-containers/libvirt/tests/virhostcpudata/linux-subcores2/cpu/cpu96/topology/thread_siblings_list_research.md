# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu96/topology/thread_siblings_list

Source group: `group-031605-4de43442006b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu96/topology/core_id`
- **Purpose**: Fixture value for Linux sysfs CPU topology `core_id` for logical CPU `96`.
- **Important symbol/config**: `2144` (core identifier as exported by kernel; not necessarily small or contiguous).
- **Dependencies**: Parsed by libvirt test code that reads sysfs-like topology files (`virhostcpudata` test fixtures).
- **Integration role**: Helps validate libvirt’s handling of large/non-trivial core IDs in synthetic host CPU datasets.
- **Risks**: Code that assumes core IDs are dense, per-package reset, or fit simplistic ranges may mis-group CPUs.
- **Study notes**: In Linux topology, `core_id` is a grouping key, not a guaranteed sequential index.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu96/topology/core_siblings_list`
- **Purpose**: Fixture for `core_siblings_list` of logical CPU `96`.
- **Important symbol/config**: `96` (CPU list format with only one listed CPU).
- **Dependencies**: Relies on Linux CPU-list syntax parsing (single value instead of ranges like `0-3`).
- **Integration role**: Exercises libvirt parsing/normalization when sibling mask collapses to a singleton list.
- **Risks**: Misinterpretation of singleton lists could break package-level grouping logic.
- **Study notes**: In real sysfs this field often spans many CPUs in the same package; this fixture appears intentionally minimal/synthetic.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu96/topology/physical_package_id`
- **Purpose**: Fixture for socket/package membership of logical CPU `96`.
- **Important symbol/config**: `16` (physical package ID).
- **Dependencies**: Consumed with other topology files (`core_id`, sibling lists) to build hierarchical CPU topology.
- **Integration role**: Validates that libvirt preserves non-zero/high package IDs and associates CPUs correctly.
- **Risks**: Logic assuming package IDs start at `0` or are contiguous may miscount sockets.
- **Study notes**: Package ID is an identifier, not a guaranteed ordinal position in a compact range.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu96/topology/thread_siblings_list`
- **Purpose**: Fixture for SMT/thread sibling set for logical CPU `96`.
- **Important symbol/config**: `96` (only itself listed, implying no SMT sibling for this CPU in fixture).
- **Dependencies**: Parsed via Linux CPU-list handling shared with other topology list files.
- **Integration role**: Tests libvirt behavior for single-thread cores / disabled SMT in host data ingestion.
- **Risks**: If code assumes at least two siblings per core on HT-capable systems, topology inference can fail.
- **Study notes**: Singleton `thread_siblings_list` is a valid edge case and important for robustness in mixed SMT environments.

