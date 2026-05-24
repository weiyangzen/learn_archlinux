# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/online

Source group: `group-030744-0f5eb7e91d34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/online`

- **Purpose**: Sysfs fixture value for CPU hotplug state in the `vircaps2xmldata` test dataset `linux-resctrl-mba_MBps`; content `1` means CPU37 is online.
- **Important symbols/configuration**: This is data-only (no code symbols). The effective “config” is the literal scalar state (`1\n`) consumed as `/sys/devices/system/cpu/cpu37/online` via file-wrapper path remapping.
- **Dependencies**: Read by libvirt test code through `virFileWrapperAddPrefix("/sys/devices/system", ...linux-resctrl-mba_MBps/system)` in `tests/vircaps2xmltest.c` and `tests/virresctrltest.c`, then parsed indirectly during capabilities/resctrl discovery.
- **Integration role**: Contributes to the CPU set that appears in expected output `tests/vircaps2xmldata/vircaps-x86_64-resctrl-mba_MBps.xml` (CPU 37 is present there). It is one element in a per-CPU fixture matrix (`cpu1..cpu47/online`).
- **Risks**: Silent behavioral drift if this value is changed inconsistently with sibling `online` files, topology, NUMA maps, or expected XML. Also notable: `cpu0` has no `online` file in this fixture (matching common sysfs behavior), so parser assumptions about universal presence would be brittle.
- **Study notes**: Treat as a contract test artifact rather than standalone logic; always validate updates against both capability XML comparison (`vircaps2xmltest`) and resctrl allocation tests (`virresctrltest`).

