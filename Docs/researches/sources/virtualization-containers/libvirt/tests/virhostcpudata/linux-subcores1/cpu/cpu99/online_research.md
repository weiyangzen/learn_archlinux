# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu99/online

Source group: `group-031426-036ab63ffd10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu99/online`

**Purpose**
- Stores the expected `online` state for logical CPU `cpu99` in a libvirt test fixture (`virhostcpudata`).
- Value `0` indicates this CPU is offline in the synthetic host CPU topology used by the test.

**Important symbols / configuration**
- Content is a single scalar: `0`.
- Interpreted as a Linux-style CPU hotplug state (`1` = online, `0` = offline), likely mirroring `/sys/devices/system/cpu/cpu99/online`.

**Dependencies**
- Consumed by libvirt test code that reads fixture trees under `tests/virhostcpudata/...`.
- Semantically depends on Linux CPU sysfs conventions for `online` files.

**Integration role**
- Participates in validating libvirt host CPU/topology parsing when some CPUs are offline.
- Helps ensure test coverage for subcore/topology handling with non-uniform CPU availability.

**Risks**
- If parser logic assumes all CPUs are online, this fixture can expose regressions.
- If fixture naming/indexing (`cpu99`) mismatches sibling topology files, tests may produce misleading failures.
- Single-value files are fragile to whitespace/format handling bugs (newline trimming, numeric parsing).

**Study notes**
- Cross-check this file against sibling `cpu99` fixture entries (topology, siblings, cache) to confirm coherent offline semantics.
- Verify whether offline CPUs should still appear in topology maps in this test scenario, and how libvirt is expected to treat them.

