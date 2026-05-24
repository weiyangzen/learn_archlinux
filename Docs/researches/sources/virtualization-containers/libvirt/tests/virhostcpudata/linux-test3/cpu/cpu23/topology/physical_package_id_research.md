# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu23/topology/physical_package_id

Source group: `group-031847-332ded9e5e1b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu23/topology/core_id`

- **Purpose**: Fixture datum for CPU topology in a libvirt test host snapshot (`linux-test3`), giving the Linux-reported core ID for logical CPU `23`.
- **Value / important symbol**: `5` (core identifier within its package/socket context).
- **Dependencies**: Read together with sibling topology files (for example `physical_package_id`, likely `thread_siblings*`, etc.) by test code that reconstructs host CPU layout from sysfs-like fixtures.
- **Integration role**: Helps validate libvirt host CPU discovery/parsing logic, especially mapping logical CPUs to cores for NUMA/scheduling/topology correctness.
- **Risks / caveats**: On its own, `core_id` is not globally unique across sockets; misinterpreting it without package/socket data can produce wrong topology assumptions.
- **Study notes**: Treat this as one coordinate in a composite key (typically package + core). Compare against other `cpu*/topology/core_id` entries to confirm expected SMT/core grouping.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu23/topology/physical_package_id`

- **Purpose**: Companion topology fixture for the same logical CPU `23`, recording the physical package (socket) ID.
- **Value / important symbol**: `1` (CPU 23 belongs to package/socket 1).
- **Dependencies**: Interpreted with `core_id` and other per-CPU topology fixture files to build full processor hierarchy in tests.
- **Integration role**: Ensures libvirt correctly distinguishes multi-socket layouts and places logical CPUs into the right package during host capability detection.
- **Risks / caveats**: Package numbering is platform/kernel-reported metadata; assuming contiguous or stable numbering across systems can be fragile outside controlled fixtures.
- **Study notes**: For topology reasoning, pair this with `core_id=5` from the same CPU path; that pair indicates “core 5 on socket 1” for logical CPU 23 in this test dataset.

