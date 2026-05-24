# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/online

Source group: `group-030332-1535962d6b10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu45/online`

- **Purpose**
  - Represents the Linux sysfs CPU hotplug state for logical CPU `45` in a libvirt test fixture.
  - Value `1` indicates this CPU is **online/enabled**.

- **Important symbols/configuration**
  - File path mirrors real sysfs: `/sys/devices/system/cpu/cpu45/online`.
  - Content: `1` (online); typical counterpart would be `0` (offline).

- **Dependencies**
  - Consumed indirectly by libvirt test logic that reads mocked sysfs trees for capability/XML generation (`vircaps2xml` test data flow).
  - Semantics depend on Linux kernel sysfs CPU hotplug conventions.

- **Integration role**
  - Part of the AMD `linux-resctrl` capability snapshot used to make test outputs deterministic.
  - Ensures CPU 45 is counted/treated as active when the fixture is parsed.

- **Risks**
  - If this value drifts from other fixture files (e.g., cpu lists, topology, sibling maps), tests may encode inconsistent CPU state assumptions.
  - Single-byte state files are easy to overlook during fixture updates, causing subtle mismatches.

- **Study notes**
  - Verify consistency with related mock files (`present`, `possible`, topology masks, and any online CPU bitmap equivalents).
  - When updating fixture CPU topology, treat all `cpu*/online` entries as a coordinated set rather than isolated edits.

