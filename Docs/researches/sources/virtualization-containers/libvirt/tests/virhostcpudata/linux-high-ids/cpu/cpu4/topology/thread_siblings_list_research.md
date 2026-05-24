# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu4/topology/thread_siblings_list

Source group: `group-031194-5bc600ebf581`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu4/topology/core_id`

- **Purpose**: Test fixture value for Linux CPU topology (`sysfs`-style) giving logical CPU4’s core identifier.
- **Important symbol/config**: `2047` (very high core ID).
- **Dependencies**: Consumed by libvirt host CPU data parsing tests under `virhostcpudata`; interpreted together with sibling/package files.
- **Integration role**: Helps validate that parsing/normalization handles large, non-small-index core IDs.
- **Risks**: Code that assumes dense/low core IDs (`int` size assumptions, array indexing by ID) may break.
- **Study notes**: Compare with `thread_siblings_list` to confirm multiple logical CPUs map to this same core.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu4/topology/core_siblings_list`

- **Purpose**: Fixture for CPUs sharing the same physical package/socket as CPU4.
- **Important symbol/config**: `4-7` (range syntax, not comma list).
- **Dependencies**: Parser must correctly decode Linux list/range format.
- **Integration role**: Verifies sibling mask/list handling for package-level grouping in host topology modeling.
- **Risks**: Incorrect range parsing can under/over-count package siblings and distort NUMA/topology decisions.
- **Study notes**: Check consistency with `physical_package_id` (same socket expected for CPUs 4–7 in this fixture set).

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu4/topology/physical_package_id`

- **Purpose**: Fixture socket/package ID for CPU4.
- **Important symbol/config**: `4095` (high socket ID).
- **Dependencies**: Read by topology collectors/tests that map CPU -> package.
- **Integration role**: Stress case for high package IDs, ensuring no implicit compact numbering assumptions.
- **Risks**: Potential overflow/truncation or sparse-ID mishandling in maps/bitsets keyed by package ID.
- **Study notes**: Validate that CPUs in `core_siblings_list` resolve to the same `physical_package_id`.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu4/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT/hyperthread siblings of CPU4 within the same core.
- **Important symbol/config**: `4-5` (CPU4 and CPU5 are thread siblings).
- **Dependencies**: Same Linux CPU-list parser path as other sibling list files.
- **Integration role**: Confirms thread-level topology derivation remains correct when IDs elsewhere (core/package) are very large.
- **Risks**: Misparsed thread siblings can break vCPU pinning, topology exposure, and scheduling assumptions in higher layers.
- **Study notes**: Cross-check with `core_id=2047`; both CPUs in `4-5` should share that core ID in the full fixture set.

