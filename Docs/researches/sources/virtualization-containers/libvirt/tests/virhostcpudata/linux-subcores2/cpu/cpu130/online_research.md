# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu130/online

Source group: `group-031473-dd9fe98b9de0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu130/online`

**Purpose**
- Test fixture data file representing Linux CPU online state for logical CPU `130`.
- Content is a single value: `0`, which in Linux sysfs convention indicates the CPU is offline.

**Important symbols / configuration**
- Raw value: `0`
- No additional keys, metadata, or formatting; parser must handle plain newline-terminated scalar content.

**Dependencies**
- Consumed by libvirt test code under `virhostcpudata` (likely code that reads per-CPU state from sysfs-like fixtures).
- Depends on Linux-style `cpu*/online` semantics being mirrored by the test harness.

**Integration role**
- Part of the `linux-subcores2` fixture set; contributes one CPU’s state to a larger topology/state reconstruction test.
- Helps validate handling of partially offline CPU sets in host CPU discovery logic.

**Risks**
- Extremely context-light fixture: easy to misread if test code assumes all CPUs are online by default.
- If parser trims/normalizes incorrectly, edge cases (`"0\n"` vs `"0"`) could break assertions.
- Renumbered/missing sibling `cpuNNN` fixture directories could make this datum inconsistent with expected topology.

**Study notes**
- Treat this as a sysfs-emulation primitive, not a standalone config.
- When tracing failures, inspect sibling files in the same fixture family (`online`, `topology/*`, `present`, etc.) to understand full expected CPU model.

