# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/topology/thread_siblings_list

Source group: `group-030226-ba041085993f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/topology/cluster_cpus`
- **Purpose:** Fixture for Linux topology `cluster_cpus` of logical CPU 30.
- **Important symbols/config:** `40000000,40000000` (hex CPU mask).
- **Dependencies:** Must match `cluster_cpus_list` and relate to `cluster_id`.
- **Integration role:** Input to libvirt `vircaps2xml` test parsing of sysfs topology.
- **Risks:** Mask/list desync or mask parsing assumptions (chunk order) can break tests.
- **Study notes:** Decodes to CPUs `30` and `62`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list for the same cluster scope.
- **Important symbols/config:** `30,62`.
- **Dependencies:** Canonical text form of `cluster_cpus` mask.
- **Integration role:** Cross-check path for parsers preferring `_list` over hex mask.
- **Risks:** Inconsistency with mask causes ambiguous topology interpretation.
- **Study notes:** Indicates CPU30’s cluster peer is CPU62.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/topology/cluster_id`
- **Purpose:** Cluster identifier for CPU30.
- **Important symbols/config:** `65535`.
- **Dependencies:** Interpreted with `cluster_cpus*`.
- **Integration role:** Lets libvirt test behavior when cluster ID is sentinel/max value.
- **Risks:** Some logic may treat `65535` as invalid/unknown; edge-case handling required.
- **Study notes:** Likely used to model “no meaningful cluster ID” on this platform layout.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/topology/core_cpus`
- **Purpose:** Core-level CPU mask for CPU30.
- **Important symbols/config:** `40000000,40000000`.
- **Dependencies:** Should match `core_cpus_list`, `thread_siblings*`, and `core_id`.
- **Integration role:** Verifies SMT sibling mapping in capability extraction.
- **Risks:** Misread bitmask width/order can swap sibling IDs.
- **Study notes:** Core consists of CPUs `30` and `62` (2 threads).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/topology/core_cpus_list`
- **Purpose:** Readable core membership list.
- **Important symbols/config:** `30,62`.
- **Dependencies:** Text equivalent of `core_cpus`.
- **Integration role:** Supports list-based topology parsing paths.
- **Risks:** Drift from mask data would indicate broken fixture integrity.
- **Study notes:** Confirms SMT pair for `core_id=10`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/topology/core_id`
- **Purpose:** Numeric core ID for CPU30.
- **Important symbols/config:** `10`.
- **Dependencies:** Interpreted with `core_cpus*` and package/die context.
- **Integration role:** Helps build hierarchical CPU topology nodes in generated capabilities.
- **Risks:** Core ID uniqueness rules vary by package; parser must scope correctly.
- **Study notes:** Core ID alone is not global identity without package context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/topology/core_siblings`
- **Purpose:** Mask of CPUs sharing higher-level core complex/package scope.
- **Important symbols/config:** `ffff0000,ffff0000`.
- **Dependencies:** Must align with `core_siblings_list` and often `package_cpus*`.
- **Integration role:** Tests grouping breadth beyond per-core SMT.
- **Risks:** Broad masks are easy to mis-parse if chunk indexing is wrong.
- **Study notes:** Represents CPUs `16-31,48-63`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/topology/core_siblings_list`
- **Purpose:** Readable list for `core_siblings`.
- **Important symbols/config:** `16-31,48-63`.
- **Dependencies:** Text form of `core_siblings` mask.
- **Integration role:** Validates range parsing in libvirt topology ingestion.
- **Risks:** Range parsing bugs (inclusive bounds) can alter CPU counts.
- **Study notes:** Same span as `package_cpus_list` in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/topology/die_cpus`
- **Purpose:** Mask of CPUs in the same die as CPU30.
- **Important symbols/config:** `f0000000,f0000000`.
- **Dependencies:** Must match `die_cpus_list` and `die_id`.
- **Integration role:** Exercises die-level topology support in capability XML generation.
- **Risks:** Partial-range masks are sensitive to off-by-one bit errors.
- **Study notes:** Decodes to CPUs `28-31,60-63`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/topology/die_cpus_list`
- **Purpose:** Readable die membership list.
- **Important symbols/config:** `28-31,60-63`.
- **Dependencies:** Text equivalent of `die_cpus`.
- **Integration role:** Used by parsers that consume `_list` files.
- **Risks:** Incorrect range handling can misplace die boundaries.
- **Study notes:** CPU30 is inside die subset tied to `die_id=5`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/topology/die_id`
- **Purpose:** Die identifier for CPU30.
- **Important symbols/config:** `5`.
- **Dependencies:** Contextualized by `die_cpus*`, package ID.
- **Integration role:** Enables hierarchical mapping: package -> die -> core -> thread.
- **Risks:** ID scoping assumptions (global vs per-package) may differ across kernels.
- **Study notes:** Should be interpreted with `physical_package_id=1`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/topology/package_cpus`
- **Purpose:** Mask for CPUs in same physical package/socket.
- **Important symbols/config:** `ffff0000,ffff0000`.
- **Dependencies:** Must match `package_cpus_list` and `physical_package_id`.
- **Integration role:** Critical for socket topology and NUMA-adjacent capability logic.
- **Risks:** If package mask mismatches siblings data, topology tree becomes inconsistent.
- **Study notes:** Includes CPUs `16-31,48-63`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/topology/package_cpus_list`
- **Purpose:** Readable package CPU set.
- **Important symbols/config:** `16-31,48-63`.
- **Dependencies:** Text form of `package_cpus`.
- **Integration role:** Validates parser handling of disjoint ranges per socket.
- **Risks:** Range union mistakes could alter perceived socket size.
- **Study notes:** Equals `core_siblings_list` in this dataset.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/topology/physical_package_id`
- **Purpose:** Physical socket/package ID.
- **Important symbols/config:** `1`.
- **Dependencies:** Interpreted with `package_cpus*` and subordinate IDs (`die_id`, `core_id`).
- **Integration role:** Anchors CPU30 under socket 1 in emitted capabilities.
- **Risks:** Wrong package ID causes cross-socket misgrouping.
- **Study notes:** Useful when verifying multi-socket fixture correctness.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/topology/ppin`
- **Purpose:** Processor package identifier value exposed by kernel.
- **Important symbols/config:** `0x2b63d75919c401b`.
- **Dependencies:** May be consumed as optional metadata; not always present on all systems.
- **Integration role:** Tests whether capability extraction tolerates/propagates PPIN-like identifiers.
- **Risks:** Hardware-derived IDs can be privacy-sensitive or unstable across environments; fixtures avoid runtime variance.
- **Study notes:** Treat as opaque hex token, not topology geometry.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/topology/thread_siblings`
- **Purpose:** SMT thread sibling mask for CPU30.
- **Important symbols/config:** `40000000,40000000`.
- **Dependencies:** Should align with `thread_siblings_list`, `core_cpus*`.
- **Integration role:** Confirms per-thread topology extraction behavior.
- **Risks:** Confusion between thread/core sibling files can produce wrong XML semantics.
- **Study notes:** Indicates 2-way SMT: CPUs `30` and `62`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu30/topology/thread_siblings_list`
- **Purpose:** Readable SMT sibling list.
- **Important symbols/config:** `30,62`.
- **Dependencies:** Text equivalent of `thread_siblings`.
- **Integration role:** Alternative parser input for thread-pair topology.
- **Risks:** Any mismatch with `core_cpus_list` would signal inconsistent fixture modeling.
- **Study notes:** Final consistency check: core/thread sibling sets are identical here (expected for SMT pair).

