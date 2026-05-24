# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu11/online

Source group: `group-031179-530d3a80871d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu11/online`

- **Purpose**: Test fixture emulating Linux sysfs `cpu11` online state for libvirt host-CPU parsing tests (`virhostcputest` high-IDs dataset).
- **Content/Symbols**: Single value `1` (CPU is online). No code symbols; this is data consumed via sysfs-style file reads.
- **Configuration Meaning**: Mirrors `/sys/devices/system/cpu/cpu11/online` semantics where `1` means enabled/online.
- **Dependencies**: Coupled to sibling fixture files under `linux-high-ids` (especially global `cpu/online` and `cpu/present`, both `0-15`) and to parser logic using `virFileReadValueBitmap(... "%s/cpu/online" ...)` and host CPU map APIs in `src/util/virhostcpu.c`.
- **Integration Role**: Helps validate that high CPU index layouts (including `cpu11`) are treated as online in the synthetic sysfs tree used by tests.
- **Risks**:  
  - Drift risk if per-CPU `cpu*/online` files and aggregate `cpu/online` bitmap diverge.  
  - Low direct coverage impact here because current map test primarily checks aggregate `cpu/online`; this per-CPU file is more relevant to topology/state consistency in broader fixture usage.
- **Study Notes**: In this dataset, all `cpu0..cpu15/online` files are `1`, so this file represents the uniform “all CPUs online” baseline, not an offline-edge-case scenario.

