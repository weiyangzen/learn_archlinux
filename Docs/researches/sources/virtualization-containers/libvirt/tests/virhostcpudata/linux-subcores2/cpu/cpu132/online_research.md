# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu132/online

Source group: `group-031475-a58649a2f184`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu132/online`

- **Purpose**
  - Test-fixture leaf file representing Linux CPU hotplug state for logical CPU `132` in a `virhostcpudata` test dataset (`linux-subcores2` scenario).

- **Important symbols/configuration**
  - File content is a single value: `0`.
  - In Linux `/sys/devices/system/cpu/cpu*/online` semantics, `0` means the CPU is **offline** (not currently schedulable).

- **Dependencies**
  - Parsed by libvirt host-CPU data test logic that reads sysfs-like fixture trees.
  - Semantics depend on Linux kernel CPU online/offline interface conventions.

- **Integration role**
  - Contributes one per-CPU state input to a larger synthetic topology/state snapshot used by libvirt tests.
  - Helps validate behavior when some CPUs exist but are disabled/offline (important for topology and capacity calculations).

- **Risks / edge cases**
  - If parser assumes all present CPUs are online, this fixture should expose that bug.
  - A plain `0` without newline handling issues can still break fragile parsers if they expect trimmed/normalized input.
  - Misinterpreting offline CPUs as absent CPUs can cause incorrect host capability reporting.

- **Study notes**
  - Compare with sibling `cpu*/online` files in the same fixture to understand expected mixed online/offline distribution.
  - Check whether test assertions distinguish **present vs online** CPUs and whether offline CPUs are excluded or specially tracked.

