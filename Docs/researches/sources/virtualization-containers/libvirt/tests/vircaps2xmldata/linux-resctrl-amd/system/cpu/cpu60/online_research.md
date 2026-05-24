# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/online

Source group: `group-030451-ebb5b0cb0d87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/online`

**Purpose**
- Test-fixture snapshot of Linux sysfs CPU state for `cpu60`.
- Encodes whether this logical CPU is online during `vircaps2xml` capability-data generation tests.

**Important symbols / configuration**
- File content: `1`
- In Linux `/sys/devices/system/cpu/cpu*/online`, `1` means the CPU is online (available to scheduler / visible as active).

**Dependencies**
- Consumed indirectly by libvirt test logic reading mocked sysfs trees under `tests/vircaps2xmldata/...`.
- Semantics depend on Linux sysfs conventions for CPU hotplug state.

**Integration role**
- Part of the AMD `linux-resctrl` fixture set.
- Helps ensure capability/parsing code handles high-index CPUs (like `cpu60`) as active when synthesizing host capabilities XML.

**Risks**
- If this value is changed to `0`, tests may model a partially offline topology and alter expected XML output.
- Single-byte fixture values are easy to overlook in reviews but can materially change topology interpretation.

**Study notes**
- Verify neighboring fixture files (`cpu59`, `cpu61`, etc.) for consistency in online/offline patterns.
- Cross-check expected XML outputs in matching `vircaps2xml` test cases to see exactly how online CPU masks are represented.

