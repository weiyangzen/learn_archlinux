# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu34/online

Source group: `group-031529-4119abbe1c8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu34/online`

- **Purpose**: Mock sysfs fixture for one logical CPU’s online state in libvirt host-CPU tests. Content `0` represents `cpu34` being offline.
- **Important symbols/configuration**:
  - File value: `0` (offline), mirroring Linux `/sys/devices/system/cpu/cpu34/online`.
  - Belongs to dataset `linux-subcores2` (documented in tests as “subcores, some of the cores are offline”).
- **Dependencies**:
  - Consumed through libvirt sysfs-reading helpers (`virFileReadValueUint` path `%s/cpu/cpu%u/online`).
  - Interacts with global bitmaps from sibling fixture files like `cpu/online` and `cpu/present`.
- **Integration role**:
  - Participates in `virhostcputest` via sysfs prefix wrapping, feeding `virHostCPUGetInfoPopulateLinux()`/`virHostCPUParseNode()` logic.
  - Helps exercise PPC subcore handling where offline secondary threads may be treated specially in topology/accounting.
- **Risks**:
  - If per-CPU `online` files drift from top-level `cpu/online` bitmap, fixture behavior can become ambiguous or mask regressions.
  - Single-character fixture values are brittle to formatting issues (newline/whitespace/parser assumptions).
- **Study notes**:
  - This file alone has no topology metadata; meaning comes from surrounding fixture tree and parser logic.
  - For debugging failures, inspect this alongside nearby `cpuNN/online` files and `linux-ppc64-subcores2.expected` to validate offline-thread accounting.

