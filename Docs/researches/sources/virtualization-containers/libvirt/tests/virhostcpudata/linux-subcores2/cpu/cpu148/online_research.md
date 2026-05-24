# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu148/online

Source group: `group-031493-0252433a9011`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu148/online`

- **Purpose**: Per-CPU sysfs fixture entry for CPU 148 online state in the `linux-subcores2` host-CPU test dataset.
- **Observed value**: `0` (CPU 148 is offline in this scenario).
- **Important symbols/configuration**:
  - Path shape matches Linux sysfs convention consumed by libvirt: `.../cpu/cpu%u/online`.
  - `linux-subcores2` is explicitly the “some cores are offline” PPC64 test case in `virhostcputest.c`.
- **Dependencies**:
  - Read path in runtime code: `virHostCPUGetOnline()` (`src/util/virhostcpu.c`) via `virFileReadValueUint("%s/cpu/cpu%u/online", ...)`.
  - Test wiring depends on `virFileWrapperAddPrefix(SYSFS_SYSTEM_PATH, ...)` to redirect sysfs reads into this fixture tree.
  - Cohesion with sibling fixture maps (`cpu/online`, `cpu/present`) is required for consistent expectations.
- **Integration role**:
  - Feeds topology/capabilities building paths that check per-thread/per-CPU online status (for example `capabilities.c` loop calling `virHostCPUGetOnline(id, &tmp)`).
  - Complements bitmap-level checks (`%s/cpu/online`) by providing CPU-local truth for specific IDs.
- **Risks**:
  - If this file’s value diverges from aggregate bitmap fixtures, tests can become internally inconsistent or mask logic bugs.
  - This fixture covers explicit-file offline behavior, not the “missing file means online” fallback branch in `virHostCPUGetOnline()`.
- **Study notes**:
  - Treat this as one data point in a larger synthetic sysfs snapshot; correctness is about cross-file consistency, not this file alone.
  - For debugging failures, compare `cpu/cpu*/online` entries against `cpu/online` and expected output files for `subcores2`.

