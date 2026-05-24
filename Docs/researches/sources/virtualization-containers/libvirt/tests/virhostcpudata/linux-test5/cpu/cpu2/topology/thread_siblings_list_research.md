# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test5/cpu/cpu2/topology/thread_siblings_list

Source group: `group-031959-c8587a692582`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test5/cpu/cpu2/topology/core_id`

- **Purpose**: Fixture value emulating Linux sysfs CPU topology for logical CPU `cpu2`.
- **Important value**: `1` (this logical CPU is mapped to core ID 1).
- **Dependencies**: Consumed by libvirt host CPU data parsing tests under `virhostcpudata` (sysfs topology reader expectations).
- **Integration role**: Helps validate per-CPU core mapping logic when reconstructing host topology from `/sys/devices/system/cpu/*/topology`.
- **Risks**: Core IDs are only meaningful with sibling/package files; inconsistent fixtures across files can produce false test behavior.
- **Study notes**: Compare with `thread_siblings_list` and `core_siblings_list` to confirm whether this CPU is single-threaded in the fixture.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test5/cpu/cpu2/topology/core_siblings_list`

- **Purpose**: Fixture for socket-level sibling mask/list for `cpu2`.
- **Important value**: `0-3` (CPUs 0 through 3 are in the same core-sibling domain, typically same package/socket on many kernels).
- **Dependencies**: Parsed by topology parsing code that handles Linux list/range syntax.
- **Integration role**: Tests normalization of sibling ranges and grouping of CPUs into higher-level topology domains.
- **Risks**: Range parsing bugs (`0-3`) are common edge points; semantic meaning can vary by architecture/kernel conventions.
- **Study notes**: Validate consistency with `physical_package_id=0`; this file implies all four CPUs belong to one package-level sibling set.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test5/cpu/cpu2/topology/physical_package_id`

- **Purpose**: Fixture for package/socket ID of logical CPU `cpu2`.
- **Important value**: `0` (CPU is on package 0).
- **Dependencies**: Used with sibling/core IDs to build socket/core/thread hierarchy in test parsing.
- **Integration role**: Anchors CPU-to-socket assignment during host capability/topology derivation.
- **Risks**: If package IDs in other CPU fixture entries are inconsistent, tests may pass/fail for the wrong reason.
- **Study notes**: Cross-check against other `cpu*/topology/physical_package_id` files in `linux-test5` to infer intended multi-socket vs single-socket model.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test5/cpu/cpu2/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT thread siblings of logical CPU `cpu2`.
- **Important value**: `2` (only itself listed; no sibling hyperthread exposed in this fixture).
- **Dependencies**: Parser logic for thread sibling lists; code that infers threads-per-core.
- **Integration role**: Supports tests for single-thread-per-core topology handling and sibling-list parsing.
- **Risks**: Single-value lists can hide parser assumptions built around ranges/commas; mismatch with `core_id`/other CPUs may skew topology inference.
- **Study notes**: Compare with thread sibling lists for `cpu0`, `cpu1`, `cpu3` to confirm if `linux-test5` models SMT disabled/absent.

