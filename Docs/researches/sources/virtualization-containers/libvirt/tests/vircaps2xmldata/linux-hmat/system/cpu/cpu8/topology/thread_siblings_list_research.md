# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu8/topology/thread_siblings_list

Source group: `group-030019-03fe69260fc3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu8/topology/core_id`

- **Purpose**: Fixture value for Linux sysfs CPU topology (`core_id`) for logical CPU 8 in a libvirt `vircaps2xml` test dataset.
- **Important symbol/config**: Value is `0`, meaning CPU8 is mapped to core index 0 **within its package/die namespace**.
- **Dependencies**: Interpreted by code that reads `/sys/devices/system/cpu/cpu*/topology/*`; relies on Linux kernel sysfs topology semantics.
- **Integration role**: Contributes to synthesized host CPU topology when libvirt converts probed capabilities to XML in tests.
- **Risks**: Easy to misread as “global core 0”; in Linux this is typically local to package/die. Test correctness depends on matching sibling/package files.
- **Study notes**: Validate against `physical_package_id` and `thread_siblings_list` for CPU8 to infer whether this represents single-thread core modeling.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu8/topology/die_id`

- **Purpose**: Fixture for per-CPU `die_id` in the same synthetic sysfs tree.
- **Important symbol/config**: Value `0`, indicating die index 0 for this CPU.
- **Dependencies**: Linux die topology support; parser logic must tolerate systems where `die_id` may be absent or constant.
- **Integration role**: Helps libvirt test die-level topology emission/normalization in generated capabilities XML.
- **Risks**: Constant `0` across CPUs can hide bugs in multi-die handling; must be paired with other CPUs’ values to test non-trivial layouts.
- **Study notes**: Check whether other fixture CPUs vary in `die_id`; if not, this dataset likely focuses on package/HMAT aspects over die complexity.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu8/topology/physical_package_id`

- **Purpose**: Fixture for socket/package placement of CPU8.
- **Important symbol/config**: Value `8`, so CPU8 is assigned to physical package/socket ID 8.
- **Dependencies**: Linux kernel package numbering (not guaranteed contiguous from 0 in synthetic fixtures).
- **Integration role**: Critical for constructing socket topology in capability XML and for validating NUMA/HMAT-aware host modeling.
- **Risks**: High package ID with `core_id=0` could be mistaken for unrealistic data unless viewed as deliberate test shaping.
- **Study notes**: Compare package IDs across neighboring CPU fixtures to determine whether this models one-core-per-socket or sparse socket IDs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu8/topology/thread_siblings_list`

- **Purpose**: Fixture cpulist showing SMT/thread siblings for CPU8.
- **Important symbol/config**: Value `8` (single-entry list), indicating no sibling hyperthread for this logical CPU.
- **Dependencies**: Linux cpulist string format parsing (`N`, `N-M`, comma-separated lists).
- **Integration role**: Drives thread/core topology inference in `vircaps2xml` tests; here it implies single-threaded core behavior for CPU8.
- **Risks**: Parsers that assume ranges or multiple siblings may miss edge case of singleton lists.
- **Study notes**: Good minimal case for validating cpulist parser behavior; verify consistency with any `thread_siblings` bitmask files if present elsewhere in fixture.

