# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/present

Source group: `group-030052-eebee1e81289`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/online`

- **Purpose**: Sysfs fixture for Linux CPU hotplug state in the `linux-resctrl-amd` capability/resctrl test dataset; value `0-63` models all 64 logical CPUs online.
- **Important symbols/configuration**: The cpulist string format (`0-63`) is parsed as a bitmap by libvirt helpers (`virFileReadValueBitmap` path readers, then bitmap parsing).  
- **Dependencies**: Consumed through test path remapping (`virFileWrapperAddPrefix("/sys/devices/system", ...)`) in `vircaps2xmltest.c` and `virresctrltest.c`; read by host CPU/cache discovery paths such as `virHostCPUGetOnlineBitmap()` and cache init logic in `virCapabilitiesInitCaches()`.
- **Integration role**: Enables deterministic cache/resctrl topology construction for the AMD resctrl fixture by defining which CPUs participate in cache enumeration.
- **Risks**:  
  - Divergence from sibling fixtures (e.g., per-CPU directories/topology or `present`) can cause inconsistent or misleading test behavior.  
  - If changed to exclude CPUs, cache bank discovery and resulting expected XML/schemata may shift.
- **Study notes**: In this dataset, `online` being full-range means no simulated CPU-offline edge case is covered for AMD resctrl tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/present`

- **Purpose**: Sysfs fixture for physically present CPUs in the same AMD resctrl test dataset; also set to `0-63`.
- **Important symbols/configuration**: Uses the same kernel cpulist grammar; intended to represent hardware presence independently from online state.
- **Dependencies**: Read by host CPU topology code via `virHostCPUGetPresentBitmap()` in Linux host CPU info paths; participates in CPU/node/socket/core/thread accounting when capabilities are built.
- **Integration role**: Acts as the upper CPU universe for topology computations; with `present == online`, tests model a fully present and fully active host.
- **Risks**:  
  - `present`/`online` mismatch is a meaningful scenario in production, but not exercised here.  
  - Overly “perfect” fixture can hide bugs in handling partially present/offline systems.
- **Study notes**: Keeping `present` aligned with directory coverage (`cpu0..cpu63`) is critical; otherwise traversal/parsing logic may encounter missing or extra CPU metadata paths.

