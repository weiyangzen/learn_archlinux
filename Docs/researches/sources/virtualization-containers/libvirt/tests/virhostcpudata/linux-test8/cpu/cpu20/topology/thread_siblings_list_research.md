# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu20/topology/thread_siblings_list

Source group: `group-032055-0f19af63174c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu20/topology/core_id`

- **Purpose**: Test fixture value for Linux sysfs CPU topology (`core_id`) for logical CPU `20` in `linux-test8`.
- **Important symbol/config**: Value is `5`, meaning CPU20 is assigned to core index 5 (within its package).
- **Dependencies**: Consumed by libvirt host CPU data parsing tests that read sysfs-like topology files.
- **Integration role**: Helps validate that libvirt reconstructs socket/core/thread hierarchy correctly from per-CPU topology entries.
- **Risks**: If `core_id` conflicts with sibling/package fixtures, tests may silently validate wrong assumptions or fail with hard-to-diagnose topology mismatches.
- **Study notes**: Compare with `thread_siblings_list` and neighboring `cpu*/topology/core_id` files to confirm expected SMT/core mapping consistency.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu20/topology/physical_package_id`

- **Purpose**: Fixture for sysfs `physical_package_id` of logical CPU `20`.
- **Important symbol/config**: Value `0` indicates CPU20 belongs to socket/package 0.
- **Dependencies**: Parsed alongside `core_id`, sibling masks/lists, and other CPUs’ package IDs by libvirt topology logic.
- **Integration role**: Anchors CPU20 to a NUMA/socket grouping used in host capability detection and test verification.
- **Risks**: Inconsistent package IDs across related CPUs can invalidate socket-level expectations in tests.
- **Study notes**: Cross-check all `cpu*/topology/physical_package_id` entries in `linux-test8` to infer total socket count used by this scenario.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu20/topology/thread_siblings_list`

- **Purpose**: Fixture for sysfs SMT sibling relationship list of logical CPU `20`.
- **Important symbol/config**: `16,20` means CPU20 shares a physical core with CPU16 (two hardware threads).
- **Dependencies**: Must align with `core_id` and equivalent sibling files for CPU16; consumed by parser handling list syntax (comma/range formats).
- **Integration role**: Validates thread-topology parsing and hyperthread pairing behavior in libvirt test coverage.
- **Risks**: Formatting or asymmetry (e.g., CPU16 not listing CPU20) can cause parser edge-case failures or inconsistent topology graphs.
- **Study notes**: Verify reciprocal sibling entry under `cpu16/topology/thread_siblings_list`; compare with any `thread_siblings` bitmask fixtures if present.

