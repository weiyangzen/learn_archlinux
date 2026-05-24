# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/online

Source group: `group-030136-a40f1d354bba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/online`

### Purpose
Represents the Linux sysfs CPU online-state for `cpu2` in a libvirt test fixture. Value `1` indicates this logical CPU is online.

### Important symbols / configuration
- File path mirrors kernel sysfs: `.../system/cpu/cpu2/online`
- Content:
  - `1` = online (enabled and schedulable)

### Dependencies
- Consumed by test logic that emulates/reads host CPU topology/state.
- Semantics depend on Linux sysfs conventions for CPU hotplug state.

### Integration role
In `vircaps2xmldata` fixture data, this helps libvirt generate capabilities XML that reflects active CPUs, especially in scenarios involving resctrl/AMD topology modeling.

### Risks
- If set incorrectly (`0` vs `1`), test expectations for CPU availability/topology can silently drift.
- Single-value fixture files are easy to overlook during updates, causing mismatches between intended and modeled host state.

### Study notes
- Treat as authoritative state input, not derived metadata.
- Cross-check with sibling CPU fixture files (`present`, `possible`, topology entries) when validating capability-generation behavior.

