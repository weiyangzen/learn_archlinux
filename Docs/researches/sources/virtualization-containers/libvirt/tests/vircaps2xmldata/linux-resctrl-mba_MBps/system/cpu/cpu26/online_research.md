# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/online

Source group: `group-030660-2a502252318c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu26/online`

**Purpose**
- Fixture value indicating whether logical CPU `26` is online in this libvirt test dataset.
- Supports capability-parsing tests (`vircaps2xml`) that emulate Linux sysfs CPU topology/state.

**Important symbols / configuration**
- File content: `1`
- In Linux sysfs semantics, `1` means the CPU is online (enabled/available for scheduling).

**Dependencies**
- Consumed alongside sibling mock sysfs files under `system/cpu/` (other CPUs, topology/state files).
- Indirectly depends on parser logic in libvirt test code that reads `.../cpu*/online`.

**Integration role**
- Contributes one per-CPU state input into the synthetic host environment for the `linux-resctrl-mba_MBps` test case.
- Likely affects generated capabilities XML and any logic that counts/filters active CPUs for resctrl/MBA-related modeling.

**Risks**
- If this value is inconsistent with the rest of the fixture (e.g., topology masks, present/possible CPU sets), tests may validate unrealistic host states.
- Ambiguity risk is low here (single canonical value), but parser assumptions about newline handling can still matter.

**Study notes**
- Treat this as atomic boolean-like sysfs data, not a numeric capacity/weight.
- When reviewing related failures, cross-check all `cpu*/online` entries plus global CPU set files for consistency.

