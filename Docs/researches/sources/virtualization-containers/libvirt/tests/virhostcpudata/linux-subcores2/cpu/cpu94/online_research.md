# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu94/online

Source group: `group-031602-561c3ad3eec3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu94/online`

**Purpose**
- Test-fixture leaf file representing CPU `94`’s Linux sysfs `online` state in a captured host-CPU dataset (`virhostcpudata` tests).

**Important symbols / configuration**
- Content is a single scalar: `0`.
- In Linux CPU sysfs conventions, `online=0` indicates the logical CPU is offline (inferred from standard `/sys/devices/system/cpu/cpu*/online` behavior).

**Dependencies**
- Consumed indirectly by libvirt test code that parses per-CPU fixture trees under `tests/virhostcpudata/...`.
- Semantically coupled to sibling per-CPU fixture files/directories (same dataset), even though this specific `cpu94` directory only contains `online`.

**Integration role**
- Contributes one data point in the `linux-subcores2` topology/state scenario.
- Neighboring fixtures show a mixed state pattern (`cpu90..95 = 0`, `cpu96 = 1`), so this file helps model partial CPU offlining rather than an all-online/all-offline host.

**Risks**
- Any parser assuming all CPUs are online, or treating missing/non-`1` as online, would mis-handle this fixture.
- If tests rely on contiguous online CPUs, this offline entry can expose indexing/topology bugs.
- Minimal fixture (only `online`) can reveal brittle code that expects additional per-CPU metadata files to always exist.

**Study notes**
- Validate where libvirt test logic maps `online=0` into host capability decisions (CPU present vs schedulable).
- Cross-check handling of sparse/partial per-CPU fixture directories in this dataset, since `cpu94` has only this single file.

