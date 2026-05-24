# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu70/online

Source group: `group-031572-c45fe300786b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu70/online`

- **Purpose**: Test fixture value for Linux sysfs-emulated CPU state; this file marks logical CPU 70 as offline (`0`) in the `linux-subcores2` dataset.
- **Important symbols/configuration**:
  - File content: `0` (newline-terminated), matching Linux-style `/sys/devices/system/cpu/cpu70/online`.
  - Reader path in code: `virHostCPUGetOnline()` reads `"%s/cpu/cpu%u/online"` in [`src/util/virhostcpu.c`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/src/util/virhostcpu.c).
  - Test harness includes `subcores2` as “some of the cores are offline” in [`tests/virhostcputest.c`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcputest.c).
- **Dependencies**:
  - Depends on libvirt test sysfs mocking (`SYSFS_SYSTEM_PATH` redirected to fixture tree).
  - Parsed by numeric-value readers (`virFileReadValueUint` path via `virHostCPUGetOnline`).
- **Integration role**:
  - Contributes one cleared bit in the online CPU bitmap used by `virHostCPUGetMap()`.
  - Helps validate behavior for partially offline CPU layouts in the `linux-subcores2` scenario.
- **Risks**:
  - Changing `0` to `1` would silently alter expected online bitmap/count and could invalidate `virhostcputest` map comparisons.
  - Deleting the file changes semantics: missing `online` is treated as online in `virHostCPUGetOnline()` (`ret == -2` fallback), so absence is not equivalent to `0`.
- **Study notes**:
  - In this fixture set, many offline CPUs appear to contain only an `online` file (no topology files), suggesting tests intentionally minimize metadata for offline entries.

