# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/node/node1/distance

Source group: `group-030504-776b5e5b76cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/node/node1/cpulist`

**Purpose**
Provides the NUMA node1 CPU membership list in Linux `cpulist` syntax for the libvirt `vircaps2xml` AMD resctrl fixture.

**Important symbols/configuration**
- Value: `16-31,48-63`
- Encodes two CPU ranges assigned to node1 (32 logical CPUs total).

**Dependencies**
- Must match `node1/cpumap` bitmask semantics.
- Must align with per-CPU directories present under `node1/` (`cpu16..cpu31`, `cpu48..cpu63`).
- Interacts with `system/node/online` (`0-1`) as one of the two online NUMA nodes in fixture data.

**Integration role**
Used by test capability parsing to reconstruct node-to-CPU topology for expected capabilities XML generation in the `linux-resctrl-amd` scenario.

**Risks**
- If `cpulist` diverges from `cpumap` or available `cpu*` entries, tests may fail or model an impossible topology.
- Non-contiguous ranges exercise parser correctness; simplification to contiguous ranges would reduce coverage.

**Study notes**
- This is complementary to node0’s `0-15,32-47`, forming an interleaved socket/CCD-style split across 0-63 CPUs.

---

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/node/node1/cpumap`

**Purpose**
Defines node1 CPU membership as a hexadecimal bitmask string, mirroring Linux sysfs `cpumap` format.

**Important symbols/configuration**
- Value: `ffff0000,ffff0000`
- Two 32-bit chunks indicate upper 16 bits set in each chunk, matching CPUs `16-31` and `48-63`.

**Dependencies**
- Must be consistent with `node1/cpulist` (`16-31,48-63`).
- Must be the complement pattern of node0’s `0000ffff,0000ffff` for full 64-CPU partitioning in this fixture.

**Integration role**
Provides alternate CPU-set encoding path used by topology/capability parsing logic; helps validate parser handling of comma-separated hex masks.

**Risks**
- Endianness/bit-order interpretation bugs are common in cpumap parsing; this fixture is sensitive to those.
- Formatting changes (missing comma, case/width differences) could break strict test expectations.

**Study notes**
- Good cross-check pattern: `cpulist` human-readable ranges + `cpumap` machine-oriented mask should resolve to identical CPU IDs.

---

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/node/node1/distance`

**Purpose**
Supplies NUMA distance matrix row for node1.

**Important symbols/configuration**
- Value: `32 10`
- Interpreted as distances from node1 to `[node0, node1]` respectively:
  - remote node0 distance `32`
  - local node1 distance `10`

**Dependencies**
- Must correspond to node ordering implied by `system/node/online` (`0-1`).
- Must be symmetric with node0 row (`10 32`) for a coherent 2-node matrix.

**Integration role**
Feeds NUMA latency/cost topology in capability generation tests, ensuring non-uniform memory access relationships are represented.

**Risks**
- Wrong ordering would silently invert local/remote semantics.
- Asymmetric or malformed row length could model invalid NUMA data and trigger parser or validation errors.

**Study notes**
- Local distance `10` and remote `32` is a typical synthetic NUMA test pattern: small self-cost, larger cross-node cost.

