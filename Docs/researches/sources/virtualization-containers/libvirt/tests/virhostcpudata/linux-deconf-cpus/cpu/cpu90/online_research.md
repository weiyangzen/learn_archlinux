# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu90/online

Source group: `group-031140-fd59e219cd95`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu90/online`

- **Purpose**
  - Test fixture input for libvirt host CPU data parsing on Linux.
  - This file mirrors `/sys/devices/system/cpu/cpu90/online` semantics for a deconfigured/offline CPU case.

- **Important symbols / configuration**
  - File content is exactly `0`.
  - In Linux sysfs CPU topology, `online=0` means the CPU is present but offline (not schedulable).

- **Dependencies**
  - Consumed by libvirt test code that reads synthetic sysfs trees under `tests/virhostcpudata/...`.
  - Depends on parser logic interpreting `online` values as boolean/CPU-state signals.

- **Integration role**
  - Part of the `linux-deconf-cpus` dataset, likely used to validate behavior when some CPUs are deconfigured or hot-unplugged.
  - Helps ensure host capability detection does not overcount offline CPUs.

- **Risks**
  - If parser mishandles `"0"` (e.g., treats missing/invalid/offline the same), host CPU accounting and NUMA/capability reporting may be wrong.
  - Single-value fixture can miss edge cases (`1`, missing file, malformed content, CPU0 special handling).

- **Study notes**
  - Compare with sibling fixtures where `online` is `1` to confirm expected state transitions.
  - Verify how tests distinguish: absent CPU directory vs present CPU with `online=0`.
  - Check whether libvirt normalizes offline CPUs differently for scheduling vs reporting.

