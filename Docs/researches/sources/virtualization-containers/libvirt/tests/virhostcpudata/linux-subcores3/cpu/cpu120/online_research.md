# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu120/online

Source group: `group-031642-1666ad24ab6e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu120/online`

- **Purpose**: Fixture value for libvirt host-CPU test data indicating whether logical CPU `120` is online in the sampled Linux topology.
- **Important symbols/configuration**: Contains a single scalar value `0`, which in Linux CPU sysfs conventions means **offline** (`1` would mean online).
- **Dependencies**: Implicitly tied to Linux CPU hotplug/sysfs semantics and the surrounding `virhostcpudata` test fixture layout (per-CPU directories with status files).
- **Integration role**: Used by libvirt test logic that reconstructs host CPU state from fixture trees; this entry contributes to expected behavior for offline CPUs in subcore/topology handling scenarios.
- **Risks**:
  - Misinterpreting `0`/`1` semantics would invert CPU availability expectations.
  - If neighboring fixture files (topology, present/possible masks, sibling CPUs) are inconsistent, tests may pass/fail for the wrong reason.
- **Study notes**:
  - Treat this as data, not logic.
  - Validate in context with other `cpu120/*` fixture files and global CPU mask files to confirm intended topology edge case coverage.

