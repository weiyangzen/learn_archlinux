# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu131/online

Source group: `group-031474-334add62a2dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu131/online`

**Purpose**
- Test-fixture leaf file representing Linux CPU hotplug state for logical CPU `131`.
- Value `0` indicates this CPU is **offline** in the captured host CPU dataset.

**Important symbols / configuration**
- File content: `0`
- Semantics match Linux sysfs-style `online` flag (`1` = online, `0` = offline).

**Dependencies**
- Consumed by libvirt test logic that reads synthetic host CPU topology/state under `virhostcpudata`.
- Implicit dependency on parser behavior expecting simple numeric text in this file.

**Integration role**
- Contributes to the `linux-subcores2` scenario by marking one specific CPU as unavailable.
- Helps validate that topology/capability detection correctly handles offline CPUs, not just present CPUs.

**Risks / edge cases**
- If tests assume all enumerated CPUs are online, this fixture can expose incorrect counting/scheduling logic.
- Fragile if parser is strict about formatting (e.g., extra whitespace/newlines handling), though current content is minimal and clean.

**Study notes**
- Cross-check sibling `cpu*/online` files in this fixture to understand intended online/offline pattern.
- Verify how `virhostcpudata` distinguishes `present` vs `online` vs topology membership when asserting expected host CPU model data.

