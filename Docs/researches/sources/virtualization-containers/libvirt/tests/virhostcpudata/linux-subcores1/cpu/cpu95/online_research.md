# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu95/online

Source group: `group-031421-ffa4e20508c2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu95/online`

- **Purpose**
  - Test fixture value indicating whether logical CPU `95` is online in this host CPU topology snapshot.
  - Content is `0`, which conventionally means **offline**.

- **Important symbols/configuration**
  - File name: `online` (matches Linux sysfs-style CPU state files like `/sys/devices/system/cpu/cpu*/online`).
  - Value: `0` (disabled/offline state).

- **Dependencies**
  - Consumed by libvirt test logic that parses captured host CPU data (`virhostcpudata` fixtures).
  - Semantics depend on Linux CPU online/offline conventions.

- **Integration role**
  - Part of a per-CPU dataset under `linux-subcores1/.../cpu95/`.
  - Likely used to validate CPU enumeration/topology behavior when some CPUs are offline, especially in subcore-related scenarios.

- **Risks**
  - If parser assumes all CPUs are online, this fixture should expose bugs.
  - Ambiguity risk is low here, but meaning relies on expected Linux numeric encoding (`0`/`1`), not documented in-file.

- **Study notes**
  - Compare with neighboring `cpu*/online` fixtures to confirm expected mixed online/offline pattern.
  - Verify whether tests treat offline CPUs as excluded from capacity/topology calculations or retained with flagged state.

