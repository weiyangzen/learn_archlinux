# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/online

Source group: `group-030849-6bcd67f0bcdf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu8/online`

- **Purpose**: Fixture value representing CPU8 online state in a mocked `/sys/devices/system/cpu/...` tree used by libvirt capability-to-XML tests (`vircaps2xml` path context).
- **Important symbols/configuration**:
  - File content is `1` (newline-terminated), which in Linux sysfs CPU hotplug semantics means **online/enabled**.
- **Dependencies**:
  - Depends on Linux sysfs conventions for `cpu*/online` values (`0`/`1`).
  - Consumed indirectly by libvirt test logic that parses synthetic host topology/capability data from fixture directories.
- **Integration role**:
  - Contributes one per-CPU state input in the `linux-resctrl-mba_MBps` test dataset.
  - Helps ensure generated capabilities/XML reflect active CPUs correctly when MBA (MBps mode) and resctrl-related fixtures are evaluated.
- **Risks / edge cases**:
  - If parser assumes different formatting (extra whitespace, missing newline, non-binary values), tests may pass/fail unexpectedly.
  - Single-value fixtures can hide behavior for offline CPUs (`0`) unless covered by sibling fixtures.
- **Study notes**:
  - Cross-check sibling `cpu*/online` files in the same fixture to verify expected CPU set composition.
  - Trace where this fixture tree is loaded in libvirt tests to confirm whether online state affects topology, NUMA, or resctrl capability emission.

