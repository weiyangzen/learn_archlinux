# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu97/online

Source group: `group-031793-892126237b8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu97/online`

- **Purpose**: Fixture for a per-CPU sysfs state file (`/sys/devices/system/cpu/cpu97/online`) in libvirt host-CPU tests. Content `0` marks CPU 97 as offline.
- **Important symbols/configuration**:
  - File value: `0` (offline).
  - Path symbolically maps to Linux sysfs CPU hotplug state for logical CPU 97.
  - Belongs to dataset `linux-subcores3`, which is labeled in test code as “subcores, invalid configuration” (`virhostcputest.c`).
- **Dependencies**:
  - Consumed indirectly through libvirt test wrappers that remap `SYSFS_SYSTEM_PATH` to `tests/virhostcpudata/linux-subcores3`.
  - Interacts with sibling fixture files such as `cpu/online` (global online mask), `cpu/present`, and per-CPU topology files (where present).
  - Paired with `linux-ppc64-subcores3.cpuinfo` and expected output `linux-ppc64-subcores3.expected`.
- **Integration role**:
  - Contributes one bit of CPU availability data used by host CPU topology/count logic and CPU map validation (`virHostCPUGetMap` test loop over all fixture dirs).
  - In this dataset, helps produce expected summary `CPUs: 21/160 ...` for PPC64 subcore parsing behavior.
- **Risks**:
  - Easy to break fixture consistency: if `cpu97/online` disagrees with aggregate `cpu/online` mask or expected output file, tests can fail in non-obvious ways.
  - Sparse per-CPU fixture directories (only `online` here) increase coupling to parser assumptions about missing topology files.
- **Study notes**:
  - Treat this as synthetic test data, not a full sysfs mirror.
  - When modifying, verify all three layers stay aligned: per-CPU `online` files, aggregate masks, and `linux-ppc64-subcores3.expected`.

