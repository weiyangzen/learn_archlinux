# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu31/topology/physical_package_id

Source group: `group-031865-6970970c12de`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu31/topology/core_id`

- **Purpose**: Test fixture value for Linux CPU topology, representing `cpu31`’s core index (`core_id`).
- **Important symbol/config**: Value is `1`, meaning logical CPU 31 is mapped to core ID 1 (within its package/NUMA context as modeled by this dataset).
- **Dependencies**: Consumed alongside sibling topology files under the same CPU directory (for example `physical_package_id`, likely `thread_siblings*`, `core_siblings*`, etc.) by libvirt host CPU data parsing tests.
- **Integration role**: Helps validate that libvirt correctly reads and reconstructs host topology from sysfs-like per-CPU files.
- **Risks**: As a single scalar fixture, risk is mostly consistency drift: if related topology files are edited without updating this value, tests may become misleading or flaky.
- **Study notes**: Interpret only in relation to the full `linux-test3` fixture; `core_id=1` alone does not indicate socket/thread layout completeness.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu31/topology/physical_package_id`

- **Purpose**: Test fixture value for Linux CPU topology, representing `cpu31`’s socket/package assignment.
- **Important symbol/config**: Value is `1`, so logical CPU 31 is assigned to physical package (socket) 1 in this synthetic host dataset.
- **Dependencies**: Paired with `core_id` and other per-CPU topology metadata in the same fixture tree; parsed by libvirt test logic that emulates reading `/sys/devices/system/cpu/.../topology/*`.
- **Integration role**: Enables verification of multi-socket topology handling and correct CPU-to-package grouping in libvirt host capability detection.
- **Risks**: Misalignment with other CPU directories (e.g., inconsistent package IDs across sibling CPUs) can silently distort intended topology coverage.
- **Study notes**: Treat as fixture ground truth for this test case, not a generic hardware assumption; validate against neighboring `cpu*/topology` entries when analyzing expected topology shape.

