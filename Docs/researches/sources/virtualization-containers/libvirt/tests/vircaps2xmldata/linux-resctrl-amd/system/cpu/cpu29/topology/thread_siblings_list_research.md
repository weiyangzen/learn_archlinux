# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/topology/thread_siblings_list

Source group: `group-030212-4037a47cc450`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/topology/cluster_cpus`
- **Purpose:** Fixture for `/sys/.../cpu29/topology/cluster_cpus` in a libvirt capability-conversion test dataset.
- **Key value:** `20000000,20000000` (hex CPU mask format).
- **Dependencies:** Must align with `cluster_cpus_list`, `thread_siblings`, and `core_cpus` masks/lists for CPU 29.
- **Integration role:** Parsed by test-side sysfs readers that emulate host CPU topology during `vircaps2xml` paths.
- **Risks:** Hex mask parsing bugs (endianness/chunk ordering) could map the wrong sibling CPUs.
- **Study notes:** Mask corresponds to CPUs `29` and `61` in list form, showing SMT pairing.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/topology/cluster_cpus_list`
- **Purpose:** Human-readable list counterpart to `cluster_cpus`.
- **Key value:** `29,61`.
- **Dependencies:** Should be semantically equivalent to `cluster_cpus` bitmask.
- **Integration role:** Validates list-vs-mask consistency in topology ingestion logic.
- **Risks:** Divergence between list and mask fixtures can hide parser regressions.
- **Study notes:** Indicates CPU 29 shares its cluster with logical CPU 61 (likely SMT sibling grouping here).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/topology/cluster_id`
- **Purpose:** Exposes cluster identifier for CPU 29 in test sysfs tree.
- **Key value:** `65535`.
- **Dependencies:** Interpreted together with `cluster_*` sibling files.
- **Integration role:** Exercises behavior when cluster ID is an “invalid/unspecified” sentinel-like value.
- **Risks:** Code may incorrectly treat `65535` as a real cluster index.
- **Study notes:** Useful edge case for architectures/kernels where cluster topology is not meaningfully provided.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/topology/core_cpus`
- **Purpose:** Core-sharing CPU mask for CPU 29 fixture.
- **Key value:** `20000000,20000000`.
- **Dependencies:** Must match `core_cpus_list` and `core_id`.
- **Integration role:** Confirms core-level sibling detection in capability generation.
- **Risks:** Misread masks could break vCPU pinning/topology reporting.
- **Study notes:** Same pair as thread siblings, consistent with 2-thread SMT core.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/topology/core_cpus_list`
- **Purpose:** List representation of core sibling set.
- **Key value:** `29,61`.
- **Dependencies:** Equivalent to `core_cpus`.
- **Integration role:** Supports tests that consume list-form topology entries.
- **Risks:** Inconsistency with mask file can invalidate fixture assumptions.
- **Study notes:** Reinforces that CPU 29 and 61 are in the same physical core.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/topology/core_id`
- **Purpose:** Core index for CPU 29.
- **Key value:** `9`.
- **Dependencies:** Should be coherent with `core_cpus(_list)` and package/die grouping.
- **Integration role:** Used by topology hierarchy builders (thread -> core -> die/package).
- **Risks:** Off-by-one or mixed numbering assumptions across hosts/tests.
- **Study notes:** Local identifier within a package scope, not globally unique by itself.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/topology/core_siblings`
- **Purpose:** Package-level sibling mask (CPUs sharing physical socket/package scope).
- **Key value:** `ffff0000,ffff0000`.
- **Dependencies:** Must match `core_siblings_list` and package files.
- **Integration role:** Feeds socket/package aggregation logic in capabilities output.
- **Risks:** Bitmask width/chunk handling errors can distort socket boundaries.
- **Study notes:** Encodes CPUs `16-31,48-63` as sharing the package neighborhood.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/topology/core_siblings_list`
- **Purpose:** List-form package sibling set.
- **Key value:** `16-31,48-63`.
- **Dependencies:** Should correspond exactly to `core_siblings` and `package_cpus_list`.
- **Integration role:** Cross-check source for parser branches preferring list files.
- **Risks:** Range parsing bugs (`a-b,c-d`) can corrupt topology maps.
- **Study notes:** Shows CPU 29 belongs to the upper half of a socket-local CPU range layout.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/topology/die_cpus`
- **Purpose:** Die-level sibling mask for CPU 29.
- **Key value:** `f0000000,f0000000`.
- **Dependencies:** Must align with `die_cpus_list` and `die_id`.
- **Integration role:** Supports die topology extraction (important for modern multi-die CPUs).
- **Risks:** Incorrect die mask interpretation affects NUMA/placement heuristics derived from caps.
- **Study notes:** Encodes a smaller subset than package siblings, indicating die partitioning inside package.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/topology/die_cpus_list`
- **Purpose:** List version of die-local CPUs.
- **Key value:** `28-31,60-63`.
- **Dependencies:** Equivalent to `die_cpus`.
- **Integration role:** Validates range parsing and die grouping in tests.
- **Risks:** If list/mask mismatch, tests may pass for one parser path and fail in real hosts.
- **Study notes:** CPU 29 sits in a 4-core-per-half-range die grouping (with SMT mates).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/topology/die_id`
- **Purpose:** Die identifier for CPU 29.
- **Key value:** `5`.
- **Dependencies:** Interpreted with `die_cpus(_list)` and package ID.
- **Integration role:** Builds intermediate topology level between core and package.
- **Risks:** Assumptions that die IDs are contiguous/global may be wrong.
- **Study notes:** Numeric die ID is fixture-specific and should be treated as host-provided label.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/topology/package_cpus`
- **Purpose:** Package (socket) CPU mask for CPU 29.
- **Key value:** `ffff0000,ffff0000`.
- **Dependencies:** Should mirror `package_cpus_list` and be consistent with `physical_package_id`.
- **Integration role:** Core input to socket topology in generated capabilities XML.
- **Risks:** Mis-scoped package masks can misreport socket count and CPU placement.
- **Study notes:** Same mask as `core_siblings`, consistent with Linux topology conventions.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/topology/package_cpus_list`
- **Purpose:** List-form socket CPU set.
- **Key value:** `16-31,48-63`.
- **Dependencies:** Equivalent to `package_cpus`; coherent with package ID `1`.
- **Integration role:** Verifies list-based package parsing path.
- **Risks:** Range normalization mistakes may alter CPU ordering/coverage.
- **Study notes:** Implies CPU 29 is in socket/package 1 with 32 logical CPUs in this fixture scope.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/topology/physical_package_id`
- **Purpose:** Socket/package numeric ID for CPU 29.
- **Key value:** `1`.
- **Dependencies:** Must agree with `package_cpus(_list)` partitioning.
- **Integration role:** Used to label CPUs into physical sockets in capabilities.
- **Risks:** Code assuming package IDs start at 0 or are dense can break.
- **Study notes:** Treat as opaque identifier from kernel topology, not necessarily ordinal index.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/topology/ppin`
- **Purpose:** Fixture for processor package identifier exposure.
- **Key value:** `0x2b63d75919c401b`.
- **Dependencies:** Consumed only if codepath reads PPIN; may be optional on some systems.
- **Integration role:** Adds realism for host CPU identity metadata handling.
- **Risks:** Sensitive/unique-like identifiers should not be overused in matching logic.
- **Study notes:** Hex scalar, not a topology mask; parsing must preserve full width.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/topology/thread_siblings`
- **Purpose:** SMT thread sibling mask for CPU 29.
- **Key value:** `20000000,20000000`.
- **Dependencies:** Should match `thread_siblings_list`, and often `core_cpus`.
- **Integration role:** Determines thread-per-core relationships in exported topology.
- **Risks:** Wrong sibling mapping can produce invalid thread/core counts in guest capabilities.
- **Study notes:** Two logical threads in the sibling set: 29 and 61.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu29/topology/thread_siblings_list`
- **Purpose:** List representation of SMT sibling set.
- **Key value:** `29,61`.
- **Dependencies:** Must be equivalent to `thread_siblings`.
- **Integration role:** Ensures parser consistency between bitmask and CSV-list topology files.
- **Risks:** If parser treats list ordering as significant, behavior may become host-format dependent.
- **Study notes:** Confirms SMT pairing and aligns with core-level sibling data in this fixture.

