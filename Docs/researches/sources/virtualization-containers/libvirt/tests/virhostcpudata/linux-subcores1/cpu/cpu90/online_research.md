# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu90/online

Source group: `group-031416-7d65c29889e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu90/online`

- **Purpose**
  - Sysfs fixture leaf for libvirt host-CPU tests (`linux-subcores1` dataset), modeling `/sys/devices/system/cpu/cpu90/online`.
  - Content `0` means logical CPU 90 is offline in this synthetic host snapshot.

- **Important symbols / configuration**
  - File value is a single state flag: `0` (offline), where sibling fixtures use `1` for online CPUs.
  - Parent bitmap fixture `.../cpu/online` for this dataset lists only CPUs `0,8,16,...,152` as online; `cpu90` being `0` is consistent with that topology pattern.

- **Dependencies**
  - Consumed indirectly by libvirt test code via sysfs path wrapping (`virFileWrapperAddPrefix(SYSFS_SYSTEM_PATH, ...)`) in `tests/virhostcputest.c`.
  - Relevant readers/comparators include `virHostCPUGetMap()` and `virFileReadValueBitmap("%s/cpu/online", SYSFS_SYSTEM_PATH)` in the same test harness.

- **Integration role**
  - Part of the `subcores1` PPC64 test scenario (“subcores, default configuration”) registered in `virhostcputest.c`.
  - Helps validate correct CPU map/topology handling when many sibling logical CPUs are offline.

- **Risks**
  - Any mismatch between per-CPU `cpu*/online` files and the aggregate `cpu/online` bitmap can cause confusing test failures or mask parser bugs.
  - Minimal file format means accidental whitespace/format drift could break strict fixture comparisons.

- **Study notes**
  - Treat this file as one datum in a coordinated fixture set, not standalone logic.
  - For debugging failures, verify consistency across:
    1. `cpu/cpu*/online` leaf files,
    2. `cpu/online` bitmap,
    3. expected output/signature files tied to `linux-subcores1`.

