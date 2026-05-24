# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/online

Source group: `group-030073-6f9d7fed3389`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/online`

**Purpose**
- Fixture value representing Linux CPU hotplug state for logical CPU 11 in a mocked `sysfs` tree used by libvirt capability-to-XML tests.

**Important symbols/configuration**
- File content: `1`
- In Linux `sysfs` semantics, `1` means the CPU is **online** (available to scheduler / active topology reporting).

**Dependencies**
- Depends on kernel/sysfs convention for `/sys/devices/system/cpu/cpu*/online` values (`0`/`1`).
- Consumed by libvirt test logic under `vircaps2xmldata` that reads mocked host CPU topology/state.

**Integration role**
- Participates in the `linux-resctrl-amd` test dataset, helping shape expected host capability output (especially CPU availability-sensitive paths).
- Likely combined with sibling per-CPU fixture files to emulate a full multi-core AMD host state.

**Risks / edge cases**
- Single-bit fixture (`1`) cannot represent transitional or partially-offline scenarios.
- If sibling CPU fixture states are inconsistent, tests may pass/fail for reasons unrelated to the target behavior.
- Assumes stable interpretation of `online` semantics across tested libvirt code paths.

**Study notes**
- Cross-check neighboring `cpu*/online` fixture files in the same dataset to understand intended topology pattern.
- Compare with any `linux-resctrl-*` fixture variants that set `0` to see how offline CPUs alter generated capabilities/XML.

