# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/kernel_max

Source group: `group-031155-f4d7b33d6fa7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/kernel_max`

- **Purpose**: Test fixture value simulating `/sys/devices/system/cpu/kernel_max` for a captured host profile (`linux-f21-mustang`).
- **Important symbols/configuration**: Single scalar `7`, meaning max CPU index is 7 (index-based), i.e. up to 8 CPUs addressable (`0..7`).
- **Dependencies**: Consumed by libvirt host CPU data parsing logic in tests that read kernel CPU topology/sysfs snapshots.
- **Integration role**: Acts as a consistency anchor for related fixture files (`online`, `present`) in this same directory.
- **Risks**: If this value diverges from range files, tests may fail for the wrong reason (fixture inconsistency rather than parser logic).
- **Study notes**: Confirm how libvirt treats `kernel_max` vs `present` during capability computation and CPU hotplug handling.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/online`

- **Purpose**: Fixture for `/sys/devices/system/cpu/online` representing currently online CPUs.
- **Important symbols/configuration**: Range string `0-7` (all eight CPUs online).
- **Dependencies**: Parsed by CPU range parsing utilities in libvirt tests; format relies on Linux CPU-list syntax.
- **Integration role**: Paired with `present` and `kernel_max` to model a no-offline-CPU baseline host state.
- **Risks**: This simple contiguous range does not exercise sparse/offline edge cases (e.g., `0-3,6`), so parser regressions may hide if only this fixture is used.
- **Study notes**: Compare with other test snapshots containing non-contiguous or partially offline CPUs to assess coverage breadth.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-f21-mustang/cpu/present`

- **Purpose**: Fixture for `/sys/devices/system/cpu/present` indicating CPUs physically/logically present to the kernel.
- **Important symbols/configuration**: Range `0-7`, matching `online` in this snapshot.
- **Dependencies**: Used by host CPU discovery tests that distinguish CPU presence from online state.
- **Integration role**: Establishes a fully present + fully online 8-CPU scenario for deterministic baseline behavior.
- **Risks**: Because `present == online` here, this fixture does not validate logic differences between present-but-offline CPUs and online CPUs.
- **Study notes**: Useful baseline fixture; pair with cases where `present` is broader than `online` to validate hotplug/state-transition logic.

