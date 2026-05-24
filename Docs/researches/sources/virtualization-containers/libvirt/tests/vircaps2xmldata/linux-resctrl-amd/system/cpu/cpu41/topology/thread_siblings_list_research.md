# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/topology/thread_siblings_list

Source group: `group-030310-b9c43c53cb45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/topology/cluster_cpus`
- **Purpose:** Fixture for `/sys/.../cluster_cpus` of logical CPU 41 in libvirt capability-conversion tests.
- **Important data:** `00000200,00000200` (hex cpumask form), matching a 2-CPU SMT pair for this topology slice.
- **Dependencies / integration:** Interpreted together with `cluster_cpus_list`; consumed by test logic that reconstructs CPU grouping.
- **Risks / study notes:** Kernel/vendor differences in cluster exposure can change mask semantics; keep hex and list variants consistent.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/topology/cluster_cpus_list`
- **Purpose:** Human-readable list form of cluster membership for CPU 41.
- **Important data:** `9,41`.
- **Dependencies / integration:** Cross-validates `cluster_cpus`; used by parsers preferring list format.
- **Risks / study notes:** Ordering/format (comma-separated, no spaces) is part of fixture fidelity.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/topology/cluster_id`
- **Purpose:** Fixture for cluster identifier of CPU 41.
- **Important data:** `65535` (commonly a sentinel meaning “no meaningful cluster ID” on some AMD/kernel combos).
- **Dependencies / integration:** Affects whether libvirt models cluster topology or treats it as absent/undefined.
- **Risks / study notes:** Sentinel handling is easy to misinterpret as a real ID; parser behavior should explicitly handle this value.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/topology/core_cpus`
- **Purpose:** Hex mask fixture for CPUs in the same core as CPU 41.
- **Important data:** `00000200,00000200`.
- **Dependencies / integration:** Must align with `core_cpus_list` and `thread_siblings*` for SMT consistency.
- **Risks / study notes:** Inconsistent masks across related files can create false topology regressions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/topology/core_cpus_list`
- **Purpose:** List-form core peer CPUs.
- **Important data:** `9,41`.
- **Dependencies / integration:** Confirms SMT sibling mapping for core-level parsing.
- **Risks / study notes:** Any renumbering of CPU IDs in fixture sets requires synchronized updates.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/topology/core_id`
- **Purpose:** Logical core ID fixture for CPU 41.
- **Important data:** `25`.
- **Dependencies / integration:** Used with sibling masks to reconstruct per-core topology in generated capabilities XML.
- **Risks / study notes:** Core IDs are package-local in practice; avoid assuming global uniqueness across sockets.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/topology/core_siblings`
- **Purpose:** Hex mask of CPUs sharing higher-level core-complex/package sibling domain.
- **Important data:** `0000ffff,0000ffff`.
- **Dependencies / integration:** Should match `core_siblings_list` and package-level files for socket/domain modeling.
- **Risks / study notes:** Domain naming can differ by architecture; tests rely on fixture’s chosen kernel representation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/topology/core_siblings_list`
- **Purpose:** List-form sibling domain for CPU 41.
- **Important data:** `0-15,32-47` (32 logical CPUs in this package domain).
- **Dependencies / integration:** Validates broad sibling scope vs. narrow core/thread scope.
- **Risks / study notes:** Range compression format must be preserved; parser bugs often appear at range boundaries.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/topology/die_cpus`
- **Purpose:** Hex mask of CPUs in same die as CPU 41.
- **Important data:** `00000f00,00000f00`.
- **Dependencies / integration:** Pairs with `die_cpus_list` and `die_id` to model die-level topology.
- **Risks / study notes:** Die boundaries are platform-specific; fixture portability across AMD generations is limited.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/topology/die_cpus_list`
- **Purpose:** Readable die membership list.
- **Important data:** `8-11,40-43`.
- **Dependencies / integration:** Should be a subset of package siblings and superset of core peers.
- **Risks / study notes:** Off-by-one mistakes in range expression can silently skew NUMA/cache interpretation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/topology/die_id`
- **Purpose:** Die index for CPU 41.
- **Important data:** `3`.
- **Dependencies / integration:** Combined with `physical_package_id` for hierarchical placement (package -> die -> core/thread).
- **Risks / study notes:** Die numbering conventions can vary by firmware/kernel; tests pin expected behavior to this snapshot.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/topology/package_cpus`
- **Purpose:** Hex mask of all CPUs in the same physical package.
- **Important data:** `0000ffff,0000ffff`.
- **Dependencies / integration:** Should align with `package_cpus_list` and `physical_package_id`.
- **Risks / study notes:** Socket-level mask width can change with host CPU count; fixture assumes 64-bit displayed split.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/topology/package_cpus_list`
- **Purpose:** List-form package membership.
- **Important data:** `0-15,32-47`.
- **Dependencies / integration:** Baseline for package scoping in capability XML derivation.
- **Risks / study notes:** If package composition changes, many sibling/die/core fixtures must be updated in lockstep.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/topology/physical_package_id`
- **Purpose:** Socket ID for CPU 41.
- **Important data:** `0`.
- **Dependencies / integration:** Root anchor for topology hierarchy in tests.
- **Risks / study notes:** Multi-socket fixtures need careful differentiation; this file alone does not encode socket count.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/topology/ppin`
- **Purpose:** Processor package identifier fixture (platform-unique identifier exposure).
- **Important data:** `0x2b63d75919c4014`.
- **Dependencies / integration:** Mostly passthrough/availability behavior testing; not typically core to topology math.
- **Risks / study notes:** PPIN can be privileged/disabled on some systems; tests using it are sensitive to kernel config expectations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/topology/thread_siblings`
- **Purpose:** Hex mask for SMT thread siblings of CPU 41.
- **Important data:** `00000200,00000200`.
- **Dependencies / integration:** Must match `thread_siblings_list` and core-level peer files.
- **Risks / study notes:** Thread/core sibling inconsistencies are a common parser regression trigger.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu41/topology/thread_siblings_list`
- **Purpose:** Readable SMT sibling list.
- **Important data:** `9,41`.
- **Dependencies / integration:** Critical for validating SMT-aware topology extraction in `vircaps2xml` test paths.
- **Risks / study notes:** Small file but high signal: mismatch here directly breaks expected thread topology outcomes.

