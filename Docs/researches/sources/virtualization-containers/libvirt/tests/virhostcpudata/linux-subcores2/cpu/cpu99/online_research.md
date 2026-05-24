# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu99/online

Source group: `group-031608-12ec7d9b0bca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu99/online`

**Purpose**
- Test-fixture leaf file representing CPU online state for `cpu99` in a mocked Linux CPU topology tree used by libvirt tests.

**Important symbols / configuration**
- Sole value: `0`
- In Linux CPU sysfs conventions, `online=0` typically means the CPU is offline (inference from standard kernel interface naming).

**Dependencies**
- Consumed by libvirt test code that parses host CPU data from fixture directories (not shown in this work item).
- Semantically tied to sibling per-CPU fixture files (e.g., topology/state files) in the same test dataset.

**Integration role**
- Provides a deterministic edge condition (high-index CPU present but offline) for host CPU/subcore detection logic.
- Helps validate that enumeration and capability logic does not assume all listed CPUs are online.

**Risks / pitfalls**
- Parsers that treat non-empty file presence as “online” could mis-handle this.
- Off-by-one or sparse-CPU-index assumptions may break when encountering `cpu99` with offline state.
- If tests silently ignore offline CPUs, expected coverage of hotplug/offline handling may be reduced.

**Study notes**
- Verify where this fixture is read in `virhostcpudata` tests and whether offline CPUs are excluded, counted separately, or surfaced in capabilities.
- Cross-check expected behavior against nearby fixture variants (`linux-subcores*`) to confirm intent for offline CPU handling.

