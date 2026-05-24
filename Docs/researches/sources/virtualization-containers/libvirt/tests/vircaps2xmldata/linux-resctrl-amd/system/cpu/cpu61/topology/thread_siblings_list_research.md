# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/topology/thread_siblings_list

Source group: `group-030464-bd6de0114948`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/topology/cluster_cpus`
- **Purpose:** Hex cpumask for CPUs in `cpu61`’s cluster domain.
- **Important value:** `20000000,20000000` (two 32-bit words) maps to CPUs 29 and 61.
- **Dependencies/integration:** Should match `cluster_cpus_list`; consumed by libvirt test input parsing for topology export.
- **Risks/study notes:** Bit-order/word-order handling is easy to get wrong in parsers.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/topology/cluster_cpus_list`
- **Purpose:** Human-readable list form of `cluster_cpus`.
- **Important value:** `29,61`.
- **Dependencies/integration:** Cross-check pair for `cluster_cpus`; validates list-vs-mask normalization in tests.
- **Risks/study notes:** Any divergence from the mask file indicates fixture corruption or parser bug.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/topology/cluster_id`
- **Purpose:** Cluster identifier for `cpu61`.
- **Important value:** `65535` (commonly treated as sentinel/unset in many topologies).
- **Dependencies/integration:** Interpreted alongside `cluster_cpus*` files.
- **Risks/study notes:** Sentinel semantics are architecture/kernel dependent; avoid hard-coding meaning beyond fixture behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/topology/core_cpus`
- **Purpose:** Hex cpumask of CPUs in the same core as `cpu61`.
- **Important value:** `20000000,20000000` => CPUs 29 and 61.
- **Dependencies/integration:** Should align with `core_cpus_list` and `thread_siblings*`.
- **Risks/study notes:** Indicates SMT pair; parser should not confuse core domain with broader sibling domains.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/topology/core_cpus_list`
- **Purpose:** List form of same-core CPUs.
- **Important value:** `29,61`.
- **Dependencies/integration:** Redundant representation of `core_cpus`; useful for parser consistency checks.
- **Risks/study notes:** Critical for tests that compare formatted CPU sets.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/topology/core_id`
- **Purpose:** Core identifier for `cpu61`.
- **Important value:** `9`.
- **Dependencies/integration:** Used with `core_cpus*` to build per-core topology in generated capabilities XML.
- **Risks/study notes:** ID is platform-defined, not guaranteed globally contiguous.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/topology/core_siblings`
- **Purpose:** Hex cpumask for CPUs sharing higher-level core-sibling domain (typically socket/package scope).
- **Important value:** `ffff0000,ffff0000` => CPUs 16–31 and 48–63.
- **Dependencies/integration:** Must match `core_siblings_list`; compared against `package_cpus` in this fixture.
- **Risks/study notes:** Large masks stress parser correctness for ranges and split words.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/topology/core_siblings_list`
- **Purpose:** List form of `core_siblings`.
- **Important value:** `16-31,48-63`.
- **Dependencies/integration:** Human-readable equivalent for test verification.
- **Risks/study notes:** Range parsing is a common edge case (inclusive bounds, comma/range mix).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/topology/die_cpus`
- **Purpose:** Hex cpumask for CPUs in same die as `cpu61`.
- **Important value:** `f0000000,f0000000` => CPUs 28–31 and 60–63.
- **Dependencies/integration:** Should match `die_cpus_list`; used to validate die-level topology support.
- **Risks/study notes:** Demonstrates nested domains (die subset of package/core-siblings).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/topology/die_cpus_list`
- **Purpose:** List form of same-die CPU set.
- **Important value:** `28-31,60-63`.
- **Dependencies/integration:** Cross-validates `die_cpus`.
- **Risks/study notes:** Useful for asserting domain containment relationships during study.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/topology/die_id`
- **Purpose:** Die identifier for `cpu61`.
- **Important value:** `5`.
- **Dependencies/integration:** Interpreted with `die_cpus*` and package identifiers in capability generation.
- **Risks/study notes:** Like other IDs, value is hardware/kernel specific and not portable logic.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/topology/package_cpus`
- **Purpose:** Hex cpumask for CPUs in same physical package/socket as `cpu61`.
- **Important value:** `ffff0000,ffff0000`.
- **Dependencies/integration:** Matches `package_cpus_list`; in this fixture equals `core_siblings`.
- **Risks/study notes:** Equality with `core_siblings` is topology-specific; should not be assumed universally.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/topology/package_cpus_list`
- **Purpose:** List form of package CPU domain.
- **Important value:** `16-31,48-63`.
- **Dependencies/integration:** Verifies mask/list consistency for package scope.
- **Risks/study notes:** Non-contiguous numbering highlights that logical CPU IDs can be interleaved.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/topology/physical_package_id`
- **Purpose:** Socket/package ID of `cpu61`.
- **Important value:** `1`.
- **Dependencies/integration:** Used with `package_cpus*` to place CPU in socket topology for libvirt capabilities.
- **Risks/study notes:** Numeric ID is platform-defined; avoid assuming socket count/indexing scheme from one fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/topology/ppin`
- **Purpose:** Protected Processor Inventory Number value exposed for this CPU.
- **Important value:** `0x2b63d75919c401b`.
- **Dependencies/integration:** Extra topology/identity attribute available to consumers that read sysfs PPIN.
- **Risks/study notes:** Hardware-unique style identifiers can be sensitive in real systems; here it is static test data.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/topology/thread_siblings`
- **Purpose:** Hex cpumask of SMT thread siblings for `cpu61`.
- **Important value:** `20000000,20000000` => CPUs 29 and 61.
- **Dependencies/integration:** Should match `thread_siblings_list`; aligns with `core_cpus*` in this fixture.
- **Risks/study notes:** Confirms 2-thread sibling pairing; parser should preserve equivalence with core-local masks when present.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu61/topology/thread_siblings_list`
- **Purpose:** List form of SMT sibling set.
- **Important value:** `29,61`.
- **Dependencies/integration:** Redundant representation for testing parser output and normalization.
- **Risks/study notes:** Tightest affinity set in this group; useful anchor when validating broader domain containment.

