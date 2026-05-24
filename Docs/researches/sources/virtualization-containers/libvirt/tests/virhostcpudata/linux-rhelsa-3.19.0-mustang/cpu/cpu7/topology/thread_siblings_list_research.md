# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu7/topology/thread_siblings_list

Source group: `group-031245-c8256be5a17e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu7/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology attribute `core_id` for logical CPU 7.
- **Important symbol/config**: Content is `7`, implying logical CPU7 maps to core ID 7 in this dataset.
- **Dependencies**: Consumed by libvirt host CPU data parsing tests that emulate `/sys/devices/system/cpu/.../topology/core_id`.
- **Integration role**: Helps test per-CPU core mapping logic when building host topology from sysfs-like files.
- **Risks**: In this fixture, `core_id == logical CPU index`; parsers that accidentally rely on this equality could pass here but fail on real systems where IDs are sparse/non-linear.
- **Study notes**: Cross-check with sibling files shows a simple 1-thread-per-core topology model.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu7/topology/core_siblings_list`

- **Purpose**: Fixture for package-level sibling mask/list for CPU7.
- **Important symbol/config**: `0-7` means all logical CPUs 0 through 7 are core siblings (same physical package/socket).
- **Dependencies**: Depends on Linux list-format parsing (`N-M` range syntax) in libvirt test code.
- **Integration role**: Validates socket/package grouping logic from sysfs topology data.
- **Risks**: Only exercises contiguous range syntax; does not cover comma-separated/disjoint sibling formats.
- **Study notes**: Consistent with a single-socket 8-CPU fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu7/topology/physical_package_id`

- **Purpose**: Fixture for socket/package ID of CPU7.
- **Important symbol/config**: `0` assigns CPU7 to physical package 0.
- **Dependencies**: Read alongside `core_siblings_list` to infer socket layout.
- **Integration role**: Confirms expected package index in synthesized host CPU topology.
- **Risks**: Single-package-only coverage may miss multi-socket edge cases (non-zero package IDs, discontinuities).
- **Study notes**: Matches `core_siblings_list=0-7`, reinforcing one-package model.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu7/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT/thread sibling list for CPU7.
- **Important symbol/config**: `7` (self-only) indicates no sibling hardware thread for this logical CPU.
- **Dependencies**: Parsed with same Linux CPU-list parser used for sibling attributes.
- **Integration role**: Exercises non-SMT/1-thread-per-core behavior in topology reconstruction.
- **Risks**: Does not test multi-thread core formats (e.g., `6,14`), so SMT handling regressions could be under-covered.
- **Study notes**: Combined with `core_id=7`, this dataset represents eight independent cores rather than hyperthreaded pairs.

