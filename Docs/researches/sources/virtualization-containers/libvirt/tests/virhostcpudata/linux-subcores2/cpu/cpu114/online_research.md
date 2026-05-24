# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu114/online

Source group: `group-031454-b1cc460c3ffe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu114/online`

**Purpose**
- Represents the Linux CPU hotplug `online` state for logical CPU `cpu114` in a libvirt test fixture (`virhostcpudata` dataset).
- Value `0` indicates this CPU is offline in the captured topology/state snapshot.

**Important symbols / configuration**
- File content: `0`
- Semantic mapping (Linux sysfs convention):  
  - `1` = online  
  - `0` = offline

**Dependencies**
- Consumed by libvirt test logic that parses mock/sysfs-like CPU state trees under `tests/virhostcpudata/...`.
- Depends on consistent interpretation of `online` flags across sibling `cpu/*/online` entries in the same fixture.

**Integration role**
- Part of a synthetic host CPU dataset used to validate CPU discovery/topology handling, especially behavior when some CPUs are present but not online.
- Helps ensure libvirt code paths correctly exclude or specially handle offline CPUs.

**Risks**
- If fixture readers assume all listed CPUs are online, this `0` can expose parsing/logic bugs.
- Drift risk if related topology files (possible/present/thread/core maps) are updated without keeping `online` states coherent.

**Study notes**
- Compare with adjacent CPU entries in the same dataset to infer intended offline pattern (isolated vs grouped offline CPUs).
- Trace tests that consume `linux-subcores2` to confirm expected behavior for offline CPUs (counting, pinning eligibility, topology reporting).

