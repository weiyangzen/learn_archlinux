# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu127/online

Source group: `group-031468-bbe5718b18e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu127/online`

- **Purpose**
  - This test fixture value represents the Linux CPU hotplug `online` state for logical CPU `127`.
  - Content `0` indicates this CPU is **offline** in the captured host CPU dataset.

- **Important symbols / configuration**
  - Raw value: `0`
  - Semantic mapping (Linux sysfs convention): `0 = offline`, `1 = online`.

- **Dependencies**
  - Consumed by libvirt test code that parses host CPU topology/state from fixture trees under `virhostcpudata`.
  - Implicitly depends on Linux-style sysfs semantics for `/sys/devices/system/cpu/cpu*/online`.

- **Integration role**
  - Part of a multi-file synthetic host snapshot (`linux-subcores2`) used to validate libvirt behavior when some CPUs/subcores are disabled.
  - Likely paired with sibling per-CPU files (topology, present/possible/online masks) to test scheduler/topology logic.

- **Risks**
  - If parser/test assumptions treat missing/invalid values as online, this `0` could be mishandled.
  - Edge-case risk around high CPU index (`cpu127`) if code has bounds/bitmask width bugs.

- **Study notes**
  - Verify where this fixture is read and how offline CPUs are filtered from topology calculations.
  - Cross-check consistency with related fixture files (`present`, `possible`, sibling CPU online states) before inferring broader host behavior.

