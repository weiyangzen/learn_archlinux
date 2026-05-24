# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/kernel_max

Source group: `group-032028-dd935951f351`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/kernel_max`

- **Purpose**: Test fixture value mirroring Linux sysfs `cpu/kernel_max`, i.e., highest possible CPU index the kernel can represent.
- **Important symbol/config**: `4095` implies max CPU ID is 4095 (capacity for 4096 logical CPUs indexed `0..4095`).
- **Dependencies**: Consumed by libvirt host CPU data parsing tests (`virhostcpudata` test input set `linux-test8`).
- **Integration role**: Provides an upper bound separate from currently present/online CPUs, validating that libvirt does not conflate kernel capacity with active topology.
- **Risks**: Off-by-one interpretation (`count` vs `max index`) can cause incorrect CPU totals. Also risk if parser assumes `kernel_max` must align with `present`.
- **Study notes**: In Linux CPU sysfs semantics, `kernel_max` is often much larger than `present`/`online`; this fixture intentionally reflects that gap.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/online`

- **Purpose**: Fixture for Linux sysfs `cpu/online`, describing CPUs currently online/usable.
- **Important symbol/config**: `0-63` (CPU IDs 0 through 63 online; 64 logical CPUs online).
- **Dependencies**: Parsed with CPU range/list logic shared across libvirt CPU topology discovery tests.
- **Integration role**: Validates range parsing and active CPU accounting in host capability detection.
- **Risks**: Parser bugs around range expansion, inclusive bounds, or sparse formats (not shown here) could miscount CPUs.
- **Study notes**: This value matches `present` in this dataset, representing a fully online present set for this scenario.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/present`

- **Purpose**: Fixture for Linux sysfs `cpu/present`, describing CPUs physically/logically present to the system.
- **Important symbol/config**: `0-63` (64 CPUs present).
- **Dependencies**: Used together with `online` and `kernel_max` to test consistency/edge behavior in host CPU data extraction.
- **Integration role**: Anchors baseline topology presence; comparison against `online` can reveal offline CPUs in other fixtures.
- **Risks**: If code assumes `present == online` universally, it may fail on real systems with hotplug/offline CPUs.
- **Study notes**: Here `present` equals `online`, so this fixture tests a “no offline CPUs” case while still keeping a large `kernel_max` mismatch.

