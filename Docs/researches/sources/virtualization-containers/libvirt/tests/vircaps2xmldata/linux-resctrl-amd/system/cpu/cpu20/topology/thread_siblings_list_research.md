# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/topology/thread_siblings_list

Source group: `group-030149-126090883404`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/topology/cluster_cpus`
- **Purpose:** Hex cpumask for CPU20’s cluster membership in the test fixture.
- **Key value:** `00100000,00100000` => CPUs `20` and `52`.
- **Dependency/integration:** Must align with `cluster_cpus_list`; consumed by libvirt capability parsing tests.
- **Risk/study note:** On this AMD fixture, cluster scope collapses to SMT pair size; easy to misread as larger grouping.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/topology/cluster_cpus_list`
- **Purpose:** Human-readable list form of `cluster_cpus`.
- **Key value:** `20,52` (same domain as mask file).
- **Dependency/integration:** Cross-checked against hex mask parser behavior.
- **Risk/study note:** If list/mask diverge, tests may pass in one parser path and fail in another.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/topology/cluster_id`
- **Purpose:** Cluster identifier for CPU20.
- **Key value:** `65535` (commonly sentinel/invalid/unset for “no cluster ID”).
- **Dependency/integration:** Tests parser handling of non-usable cluster IDs on AMD/topology variants.
- **Risk/study note:** Treating `65535` as real ID can create fake cluster topology.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/topology/core_cpus`
- **Purpose:** Hex cpumask for CPUs sharing core with CPU20.
- **Key value:** `00100000,00100000` => CPUs `20,52`.
- **Dependency/integration:** Should match thread sibling domain for SMT.
- **Risk/study note:** Indicates 2-way SMT for this core; parser must support multiword masks.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/topology/core_cpus_list`
- **Purpose:** List form of `core_cpus`.
- **Key value:** `20,52`.
- **Dependency/integration:** Used to validate list parsing against bitmask parsing.
- **Risk/study note:** Strong consistency check point with `thread_siblings_list`.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/topology/core_id`
- **Purpose:** Core index reported for CPU20.
- **Key value:** `16`.
- **Dependency/integration:** Combined with package/die IDs to build hierarchical topology.
- **Risk/study note:** Core IDs are not globally unique across packages; scope matters.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/topology/core_siblings`
- **Purpose:** Hex cpumask for CPUs in same physical package/socket domain.
- **Key value:** `ffff0000,ffff0000` => CPUs `16-31,48-63`.
- **Dependency/integration:** Should align with `package_cpus`.
- **Risk/study note:** Large masks test parser handling of ranges and upper CPU indices.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/topology/core_siblings_list`
- **Purpose:** List form of package-level sibling domain.
- **Key value:** `16-31,48-63`.
- **Dependency/integration:** Verifies range-list normalization in fixture consumers.
- **Risk/study note:** Implies CPU20 belongs to upper-half CPU index blocks in this synthetic host snapshot.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/topology/die_cpus`
- **Purpose:** Hex cpumask for CPUs in same die as CPU20.
- **Key value:** `00f00000,00f00000` => CPUs `20-23,52-55`.
- **Dependency/integration:** Intermediate scope between core and package in topology reconstruction.
- **Risk/study note:** Good signal for validating die-aware placement logic.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/topology/die_cpus_list`
- **Purpose:** List representation of `die_cpus`.
- **Key value:** `20-23,52-55`.
- **Dependency/integration:** Must stay consistent with mask file; used by alternate parsing paths.
- **Risk/study note:** Shows die-local contiguous ranges per SMT plane.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/topology/die_id`
- **Purpose:** Die identifier within package.
- **Key value:** `6`.
- **Dependency/integration:** Combined with `physical_package_id` to locate CPU20 in socket/die matrix.
- **Risk/study note:** Die numbering is platform-specific and not guaranteed dense.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/topology/package_cpus`
- **Purpose:** Hex cpumask for CPUs in same package as CPU20.
- **Key value:** `ffff0000,ffff0000` => CPUs `16-31,48-63`.
- **Dependency/integration:** Mirrors `core_siblings`; parser should treat these domains consistently.
- **Risk/study note:** Any mismatch with `core_siblings` in fixtures may indicate stale test data.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/topology/package_cpus_list`
- **Purpose:** List form of package domain.
- **Key value:** `16-31,48-63`.
- **Dependency/integration:** Supports list-based topology readers.
- **Risk/study note:** Reinforces package size expectation (32 logical CPUs here).

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/topology/physical_package_id`
- **Purpose:** Socket/package ID for CPU20.
- **Key value:** `1`.
- **Dependency/integration:** Top-level grouping key for CPU topology in libvirt capabilities.
- **Risk/study note:** Package IDs can be non-zero-based on some systems; do not assume starting at 0.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/topology/ppin`
- **Purpose:** Protected Processor Inventory Number exposure in fixture.
- **Key value:** `0x2b63d75919c401b`.
- **Dependency/integration:** May be included/ignored by consumers depending on privilege and kernel config.
- **Risk/study note:** Hardware identifier can be sensitive; avoid leaking real values outside controlled tests.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/topology/thread_siblings`
- **Purpose:** Hex cpumask for SMT thread siblings of CPU20.
- **Key value:** `00100000,00100000` => CPUs `20,52`.
- **Dependency/integration:** Should match `core_cpus` in SMT systems where a core equals thread sibling set.
- **Risk/study note:** Critical for vCPU pinning and topology exposure correctness.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu20/topology/thread_siblings_list`
- **Purpose:** List form of SMT sibling set.
- **Key value:** `20,52`.
- **Dependency/integration:** Paired with `thread_siblings` for dual-format parser validation.
- **Risk/study note:** Confirms 2-thread SMT mapping for this logical core; useful anchor when checking all related topology files.

