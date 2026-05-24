# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/kernel_max

Source group: `group-031229-569a94bafab3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/kernel_max`

- **Purpose**: Test fixture value mirroring Linux `cpu/kernel_max` semantics for a captured host profile (`linux-rhelsa-3.19.0-mustang`).
- **Important symbols/config**: Literal `4095`, which implies kernel supports CPU indices `0..4095` (capacity ceiling), not current active CPUs.
- **Dependencies**: Consumed by libvirt host CPU data test logic that parses sysfs-like files from fixture trees.
- **Integration role**: Helps verify libvirt distinguishes between maximum possible CPU index and currently present/online sets.
- **Risks**: Easy to misread as “actual CPU count”; stale fixture could mask regressions if parser behavior changes around high kernel_max values.
- **Study notes**: Compare handling against `present`/`online` in same fixture; ensure tests assert semantic differences, not just numeric parsing.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/online`

- **Purpose**: Fixture for online CPU mask in sysfs range format.
- **Important symbols/config**: `0-7` means CPUs 0 through 7 are currently online (8 online CPUs).
- **Dependencies**: Range-list parser in libvirt test path for host CPU discovery.
- **Integration role**: Validates conversion from kernel cpulist format to internal CPU bitmap/topology state used by libvirt.
- **Risks**: Off-by-one or range parsing bugs (`0-7` vs count `7`); parser assumptions may break with comma-separated/disjoint ranges if not also covered elsewhere.
- **Study notes**: Useful baseline “contiguous small range” case; pair with non-contiguous fixtures to test parser completeness.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/present`

- **Purpose**: Fixture for present CPU mask (CPUs physically/logically present to kernel), separate from online state.
- **Important symbols/config**: `0-7` indicates present set matches online set in this profile.
- **Dependencies**: Same cpulist parsing path as `online`, but mapped to a different semantic field.
- **Integration role**: Ensures libvirt can ingest and compare `present` vs `online` correctly when constructing host capabilities.
- **Risks**: If tests only use matching `present`/`online`, they may miss regressions where offline-but-present CPUs must be represented.
- **Study notes**: Add/locate contrasting fixtures where `present` is larger than `online` to cover hotplug/offline scenarios.

