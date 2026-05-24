# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu22/online

Source group: `group-032058-69744a94df18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu22/online`

- **Purpose**: Fixture leaf that emulates Linux sysfs per-CPU state (`/sys/devices/system/cpu/cpu22/online`) for libvirt host-CPU tests.
- **Key value / symbol**: File contains `1` (CPU is online/enabled in this snapshot).
- **Configuration semantics**: Uses kernel-style boolean text encoding (`0`/`1`) rather than structured format; this is part of the synthetic `linux-test8` sysfs tree.
- **Dependencies**: Meaning is only valid with sibling fixture data, especially:
  - `cpu/online` (`0-63`) and `cpu/present` (`0-63`) for global CPU map expectations.
  - `cpu/cpu22/topology/*` for socket/core/thread relationships of this same logical CPU.
- **Integration role**: Loaded indirectly when `virhostcputest` remaps `SYSFS_SYSTEM_PATH` to `virhostcpudata/linux-test8`; host CPU discovery/parsing code then reads this sysfs-like hierarchy during comparison tests.
- **Risks**:
  - **Fixture inconsistency risk**: If this file is changed to `0` without updating global masks/topology expectations, tests can become internally contradictory.
  - **Coverage risk**: Single-bit files like this validate parsing shape, but do not by themselves validate mixed online/offline edge cases unless paired with datasets containing offline CPUs.
- **Study notes**:
  - Treat this as ABI-faithful test data, not business logic.
  - When auditing failures, first check consistency between per-CPU `online` files and aggregate `cpu/online` bitmap before inspecting parser code.

