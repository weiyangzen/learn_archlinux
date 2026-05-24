# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/kernel_max

Source group: `group-031210-e963579d690d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/kernel_max`

- **Purpose**: Test fixture value mirroring Linux `sysfs` CPU topology limit (`/sys/devices/system/cpu/kernel_max`) for this captured host profile.
- **Important symbols/configuration**: `4095` indicates kernel CPU index ceiling (max logical CPU ID), not the count of currently available CPUs.
- **Dependencies**: Consumed by libvirt host CPU data test logic that parses sysfs-like files from fixture directories.
- **Integration role**: Provides an upper-bound topology datum alongside `possible/present/online/offline` to validate parser behavior against realistic host snapshots.
- **Risks**: Easy to misread as “4096 CPUs active”; it is only an index limit. If test code assumes consistency with `possible`, this fixture intentionally shows a sparse/large kernel limit versus small active range.
- **Study notes**: Compare interpretation rules between `kernel_max` and bitmap-range files (`0-7`) to avoid count/index confusion.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/offline`

- **Purpose**: Fixture for offline CPU list (`/sys/devices/system/cpu/offline`).
- **Important symbols/configuration**: Empty content means no CPUs are marked offline in this snapshot.
- **Dependencies**: Same sysfs parser path as other CPU state files.
- **Integration role**: Complements `online=0-7` to represent a fully online `present` set.
- **Risks**: Parser edge case: truly empty file vs whitespace/newline handling. Tests should ensure empty means “none,” not parse error.
- **Study notes**: Good case for validating default/empty-list normalization behavior.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/online`

- **Purpose**: Fixture for online CPU set (`/sys/devices/system/cpu/online`).
- **Important symbols/configuration**: `0-7` encodes CPUs 0 through 7 online.
- **Dependencies**: Linux CPU range-list parser (comma/range syntax).
- **Integration role**: Primary runtime-availability set used by host capability detection and scheduling-related logic in tests.
- **Risks**: Off-by-one/range parsing bugs (`0-7` must map to 8 CPUs). Must stay coherent with `present` and `possible` in expected assertions.
- **Study notes**: Useful canonical compact-range example for parser unit coverage.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/possible`

- **Purpose**: Fixture for possible CPU set (`/sys/devices/system/cpu/possible`), i.e., CPUs kernel can potentially manage.
- **Important symbols/configuration**: `0-7` indicates possible CPUs limited to first 8 logical IDs in this host profile.
- **Dependencies**: Same CPU bitmap-range parsing as other set files.
- **Integration role**: Provides capacity envelope; compared with `present/online` for topology consistency checks.
- **Risks**: If logic conflates `possible` with `kernel_max`, it may overestimate capacity. Here `possible` is narrow while `kernel_max` is large.
- **Study notes**: Demonstrates real-world divergence between architectural kernel limit and host-configured CPU mask.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhel74-moonshot/cpu/present`

- **Purpose**: Fixture for present CPU set (`/sys/devices/system/cpu/present`), i.e., physically/virtually present CPUs.
- **Important symbols/configuration**: `0-7` means 8 CPUs present.
- **Dependencies**: Shared range parser and topology consistency checks.
- **Integration role**: Baseline hardware-present set; with `online=0-7` and empty `offline`, indicates all present CPUs are online.
- **Risks**: Misinterpretation across hotplug scenarios; in this fixture no hotplug delta is represented.
- **Study notes**: Together with `online/offline`, this snapshot models a simple steady-state host CPU availability profile.

