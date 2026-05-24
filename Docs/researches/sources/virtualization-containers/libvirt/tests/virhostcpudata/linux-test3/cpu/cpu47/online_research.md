# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu47/online

Source group: `group-031898-bbb8e2284e1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu47/online`

- **Purpose**: Per-CPU sysfs fixture file used by libvirt host CPU tests (`virhostcputest`) when `/sys/devices/system` is remapped to `virhostcpudata/linux-test3`. It models CPU 47’s hotplug state.
- **Content / key value**: Single value `1` (newline-terminated), matching Linux sysfs semantics for `cpu*/online` where `1` means online.
- **Important symbols/configuration tied to this file**:
  - `SYSFS_SYSTEM_PATH` test remapping via `virFileWrapperAddPrefix(...)` in `virhostcputest.c`.
  - Runtime reader `virHostCPUGetOnline()` reads `"%s/cpu/cpu%u/online"` from `virhostcpu.c`.
  - Dataset-level bitmap expectations also come from `cpu/online` (`0-47`) and `cpu/present` (`0-47`) in the same fixture tree.
- **Dependencies**:
  - Neighbor fixture files under `linux-test3/cpu/` (especially top-level `online`, `present`, and `cpu47/topology/*`) must stay coherent.
  - Parsing depends on libvirt bitmap/value readers (`virFileReadValueUint`, `virFileReadValueBitmap`).
- **Integration role**: Contributes CPU-local state used in topology/map derivation for test scenario `linux-test3` (x86_64 in test table), validating libvirt behavior against synthetic sysfs data.
- **Risks**:
  - Inconsistency risk if this file conflicts with top-level bitmap (`cpu/online`) or with expected test outputs.
  - Formatting risk if non-numeric or malformed content is introduced; parsers expect sysfs-like numeric text.
- **Study notes**:
  - In current fixture, `cpu47/online=1` is consistent with aggregate `online=0-47` and `present=0-47`.
  - For CPUs without an `online` file on real systems, libvirt treats missing file as online; this fixture explicitly exercises the present-file path instead.

