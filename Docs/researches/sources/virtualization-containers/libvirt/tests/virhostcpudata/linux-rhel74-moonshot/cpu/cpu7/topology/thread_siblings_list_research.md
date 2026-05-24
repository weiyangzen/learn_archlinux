# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/cpu7/topology/thread_siblings_list

Source group: `group-031226-dbfe6f53c372`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/cpu7/topology/core_id`

- **Purpose:** Fixture value for Linux sysfs CPU topology, identifying the core index for logical CPU `7`.
- **Important symbol/config:** Value is `7` (core ID as exposed by `/sys/devices/system/cpu/cpu7/topology/core_id` in captured host data).
- **Dependencies:** Interpreted alongside sibling/package topology files in the same fixture tree.
- **Integration role:** Used by libvirt host CPU data tests to validate topology parsing and normalization logic against known host snapshots.
- **Risks:** Alone, `core_id=7` could be misread as global uniqueness; in Linux it is typically meaningful within a package/socket context.
- **Study notes:** Compare with `physical_package_id` and sibling lists to confirm whether this represents 1 thread per core on an 8-core single-socket layout.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/cpu7/topology/core_siblings_list`

- **Purpose:** Captures cpumask/list of logical CPUs sharing the same physical package as CPU `7`.
- **Important symbol/config:** Value `0-7` indicates CPUs 0 through 7 are package siblings.
- **Dependencies:** Depends on Linux kernel topology export format (cpulist syntax) and parser behavior in libvirt tests.
- **Integration role:** Verifies libvirt correctly reads and interprets package-level sibling masks from host capability fixtures.
- **Risks:** Range syntax parsing bugs (`0-7`) can cause off-by-one or mask expansion errors; platform differences in reporting format may affect portability.
- **Study notes:** Combined with `thread_siblings_list=7`, this suggests all CPUs are in one socket but no SMT sibling pair for CPU7.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/cpu7/topology/physical_package_id`

- **Purpose:** Provides socket/package identifier for logical CPU `7`.
- **Important symbol/config:** Value `0` indicates CPU7 is on physical package 0.
- **Dependencies:** Correlates with `core_siblings_list` and other CPU directories in this host snapshot.
- **Integration role:** Supports test assertions for socket mapping in libvirt host CPU topology ingestion.
- **Risks:** Package IDs are host/kernel-reported integers and not guaranteed to be contiguous or stable across hardware/firmware changes.
- **Study notes:** With package ID 0 and siblings `0-7`, fixture likely models a single-socket machine for this test dataset.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/cpu7/topology/thread_siblings_list`

- **Purpose:** Encodes logical CPUs that are SMT/hyperthread siblings of CPU `7`.
- **Important symbol/config:** Value `7` means only itself is listed as thread sibling.
- **Dependencies:** Linux topology semantics for `/thread_siblings_list`; interpreted by libvirt parsing code under test.
- **Integration role:** Helps validate thread-topology handling, especially no-SMT or SMT-disabled scenarios in fixture-based tests.
- **Risks:** Could be misinterpreted if code assumes at least two siblings when SMT exists; behavior differs across architectures/kernels.
- **Study notes:** Self-only sibling list strongly indicates 1 thread per core for CPU7 in this captured environment.

