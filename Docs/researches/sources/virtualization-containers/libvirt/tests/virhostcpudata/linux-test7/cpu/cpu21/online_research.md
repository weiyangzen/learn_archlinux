# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu21/online

Source group: `group-032006-a7557a46ad30`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu21/online`

- **Purpose**: Sysfs fixture leaf for CPU hotplug state in libvirt host-CPU tests; models `/sys/devices/system/cpu/cpu21/online`.
- **Content**: Single value `1` (CPU21 is online).
- **Important symbols/configuration**:
  - Binary-like state encoding used by Linux sysfs CPU hotplug files: `1` = online, `0` = offline.
  - Works alongside sibling fixture files like `cpu21/topology/core_id` (`3`) and `cpu21/topology/physical_package_id` (`1`).
- **Dependencies**:
  - Part of `virhostcpudata/linux-test7` fixture tree.
  - Consumed indirectly by test code that remaps `SYSFS_SYSTEM_PATH` to fixture data (`virFileWrapperAddPrefix(...)`) in `tests/virhostcputest.c`.
  - Coexists with aggregate bitmap fixtures `cpu/online` and `cpu/present` (both `0-23` in `linux-test7`).
- **Integration role**:
  - Contributes one per-CPU datapoint to host CPU discovery/topology parsing paths under test.
  - Helps validate consistency between per-CPU online files and global online bitmap expectations.
- **Risks**:
  - If this value diverges from `cpu/online` range data, tests may become misleading or fail for the wrong reason.
  - As a minimal one-byte fixture, accidental whitespace/newline or wrong digit can silently alter semantics.
- **Study notes**:
  - `linux-test7` appears to model a fully online 24-CPU host (`0-23`), and this file matches that scenario.
  - For behavior exploration, compare with fixture sets that intentionally include offline cores (for example the `subcores*` datasets referenced by `virhostcputest.c`).

