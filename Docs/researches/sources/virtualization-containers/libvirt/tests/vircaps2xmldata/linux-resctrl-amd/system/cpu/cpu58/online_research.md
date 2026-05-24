# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu58/online

Source group: `group-030430-c0563524fad0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu58/online`

- **Purpose**
  - Sysfs fixture leaf used by libvirt tests to represent per-CPU online state for `cpu58` in the `linux-resctrl-amd` dataset.
  - Content is `1`, meaning this logical CPU is online.

- **Important symbols / configuration**
  - Effective key-value is: `cpu58.online = 1`.
  - Mirrors Linux sysfs semantics consumed by `virHostCPUGetOnline()` (`/sys/devices/system/cpu/cpu%u/online`).

- **Dependencies**
  - Indirectly read through test path prefixing (`virFileWrapperAddPrefix("/sys/devices/system", ...)`) in:
    - `tests/vircaps2xmltest.c`
    - `tests/virresctrltest.c`
  - Parsed by host CPU topology logic in `src/util/virhostcpu.c` via online bitmap/per-CPU online checks.

- **Integration role**
  - Part of a coherent 64-CPU fixture (`cpu0..cpu63`) where per-CPU `online` files and top-level `cpu/online` (`0-63`) align.
  - Supports deterministic capability/resctrl test outputs by emulating an all-online AMD host CPU topology.

- **Risks**
  - If this value diverges from related fixture files (for example top-level `cpu/online`), tests may fail or produce topology/count mismatches.
  - Non-`0/1` content would break integer parsing expectations in `virFileReadValueUint`.

- **Study notes**
  - In real Linux sysfs, missing `cpuN/online` can imply “always online”; here file is present explicitly, so behavior is unambiguous.
  - This file is data-only (no code path), but it is critical to fixture consistency across the `linux-resctrl-amd/system/cpu` tree.

