# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/online

Source group: `group-030220-b73a5f3642a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/online`

- **Purpose**
  - Sysfs fixture node representing CPU30 online state in the `linux-resctrl-amd` test snapshot.
  - Content is `1`, meaning this logical CPU is enabled in the mocked host view.

- **Important symbols/configuration**
  - Path shape is significant: `system/cpu/cpu30/online` mirrors `/sys/devices/system/cpu/cpu30/online`.
  - Value `1` is the key config bit (online).  
  - In this fixture set, top-level `system/cpu/online` and `system/cpu/present` are `0-63`, and per-CPU `online` files exist for all 64 CPUs, so this file is part of a fully-online topology.

- **Dependencies**
  - Consumed through libvirt test file wrapping, not directly by test code:
    - `tests/vircaps2xmltest.c` maps `/sys/devices/system` to `vircaps2xmldata/linux-resctrl-amd/system` via `virFileWrapperAddPrefix(...)`.
  - Effective readers are libvirt capability/NUMA/cache discovery paths invoked by `virCapabilitiesInitCaches(...)` and related host capability init.

- **Integration role**
  - Contributes one CPU’s state to the `resctrl-amd` capabilities generation test (`DO_TEST_FULL("resctrl-amd", ...)`).
  - Helps ensure generated capabilities/XML reflect an AMD host where CPU30 is available for scheduling/topology/cache association.

- **Risks**
  - Fixture inconsistency risk: if this value diverges from sibling CPU `online` files or from global `cpu/online` bitmap, test behavior can become non-representative or brittle.
  - Limited scenario coverage: only online (`1`) state here; offline CPU behavior is not exercised by this file/dataset.

- **Study notes**
  - Treat this as atomic but topology-coupled data: changes should be validated against `system/cpu/online`, NUMA node CPU maps, and expected `vircaps-*-resctrl-amd.xml`.
  - For offline-state experiments, flipping this to `0` likely requires coordinated updates across related fixture files and expected outputs.

