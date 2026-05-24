# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu91/online

Source group: `group-031599-c624a2acbfc7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu91/online`

- **Purpose:** Sysfs-fixture leaf file representing Linux per-CPU online state for `cpu91` in libvirt host CPU data tests.
- **Content / symbol:** The file contains `0`, matching Linux `/sys/devices/system/cpu/cpu*/online` semantics where `0` means the CPU is offline.
- **Configuration significance:** This is part of the `linux-subcores2` snapshot; it models a sparse-online topology scenario (dataset-level `cpu/online` is `0,8,16,24,32,48,96,136`, which excludes `91`).
- **Dependencies:** Consumed indirectly by libvirt test code that parses synthetic sysfs trees under `tests/virhostcpudata`; behavior depends on parser handling of per-CPU `online` files and newline-terminated scalar values.
- **Integration role:** Helps validate host CPU discovery/counting/topology logic when many logical CPUs exist but only selected CPUs are online.
- **Risks:** If this value diverges from aggregate `cpu/online` expectations, tests can become inconsistent; parser bugs around whitespace, missing files, or interpreting `0/1` booleans could cause false topology/availability results.
- **Study notes:** Nearby `cpu90/online` and `cpu92/online` also contain `0`, suggesting this region is intentionally modeled as offline-only entries with minimal metadata (often no `topology/*` alongside these offline CPUs).

