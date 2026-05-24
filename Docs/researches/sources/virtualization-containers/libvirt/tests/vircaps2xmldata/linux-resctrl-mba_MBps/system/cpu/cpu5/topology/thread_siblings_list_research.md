# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/topology/thread_siblings_list

Source group: `group-030834-f8fd00020941`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/topology/cluster_cpus`
- **Purpose:** Hex CPU mask for CPUs in `cpu5`’s cluster (`0000,20000020`).
- **Important data:** Encodes CPUs `5` and `29` (matches `cluster_cpus_list`).
- **Dependencies/integration:** Consumed with `cluster_cpus_list` by topology parsing in `vircaps2xmldata` test fixtures.
- **Risks/study notes:** Parser must handle comma-separated hex mask format correctly and keep mask/list consistency.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/topology/cluster_cpus_list`
- **Purpose:** Human-readable cluster membership list for `cpu5`.
- **Important data:** `5,29` indicates a 2-thread cluster grouping in this fixture.
- **Dependencies/integration:** Cross-check companion mask file `cluster_cpus`; likely used in expected capability XML generation.
- **Risks/study notes:** Ordering and delimiter parsing must stay stable; mismatch with mask should fail tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/topology/cluster_id`
- **Purpose:** Numeric cluster identifier for `cpu5`.
- **Important data:** `146` (non-small ID, showing IDs need not be contiguous/minimal).
- **Dependencies/integration:** Joined with cluster CPU membership files to build complete topology node identity.
- **Risks/study notes:** Avoid assumptions that IDs are sequential or socket-local.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/topology/core_cpus`
- **Purpose:** Hex mask for CPUs in the same core as `cpu5`.
- **Important data:** `0000,20000020` -> CPUs `5,29`.
- **Dependencies/integration:** Mirrors `thread_siblings`/`core_cpus_list`; validates SMT/core parsing path.
- **Risks/study notes:** Core-vs-thread files can be identical on SMT systems; parser should not double-count semantics.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/topology/core_cpus_list`
- **Purpose:** List form of same-core CPU set.
- **Important data:** `5,29`.
- **Dependencies/integration:** Consistency check against `core_cpus`; feeds capability topology modeling.
- **Risks/study notes:** Must parse as CPU IDs, not core IDs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/topology/core_id`
- **Purpose:** Core index for `cpu5`.
- **Important data:** `9`.
- **Dependencies/integration:** Combined with package/die IDs and sibling masks to map topology hierarchy.
- **Risks/study notes:** Core IDs are per-package in many systems; global uniqueness should not be assumed.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/topology/core_siblings`
- **Purpose:** Hex mask of CPUs sharing package-level sibling domain with `cpu5`.
- **Important data:** `aaaa,aaaaaaaa` (pattern of odd CPUs).
- **Dependencies/integration:** Pairs with `core_siblings_list`; influences socket/package topology emitted by tests.
- **Risks/study notes:** Nontrivial hex pattern stresses mask decoding logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/topology/core_siblings_list`
- **Purpose:** List form of package/core-sibling domain.
- **Important data:** `1,3,5,...,47` (all odd CPUs up to 47).
- **Dependencies/integration:** Must align with `core_siblings`, `die_cpus_list`, `package_cpus_list` in this fixture.
- **Risks/study notes:** Tests odd/even partitioning behavior; useful for validating NUMA/topology asymmetry handling.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/topology/die_cpus`
- **Purpose:** Hex mask of CPUs in same die as `cpu5`.
- **Important data:** `aaaa,aaaaaaaa`.
- **Dependencies/integration:** Should match die list and likely package mask in this synthetic topology.
- **Risks/study notes:** Die and package domains being identical is valid; code must not force distinction.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/topology/die_cpus_list`
- **Purpose:** List form of die membership.
- **Important data:** Odd CPUs `1..47`.
- **Dependencies/integration:** Cross-file consistency with `die_cpus`, `die_id`.
- **Risks/study notes:** Large sibling sets test parser scalability beyond small core counts.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/topology/die_id`
- **Purpose:** Die identifier containing `cpu5`.
- **Important data:** `1`.
- **Dependencies/integration:** Hierarchy key between core and package levels in capability construction.
- **Risks/study notes:** Do not infer single-die system globally from one CPU entry.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/topology/package_cpus`
- **Purpose:** Hex mask for package membership.
- **Important data:** `aaaa,aaaaaaaa`.
- **Dependencies/integration:** Mirrors `package_cpus_list`; contributes socket topology in generated XML.
- **Risks/study notes:** Same data as die/core-siblings here; parser must tolerate overlapping domains.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/topology/package_cpus_list`
- **Purpose:** List form of package CPU set.
- **Important data:** Odd CPUs `1..47`.
- **Dependencies/integration:** Tied to `physical_package_id`; central for socket-level capability mapping.
- **Risks/study notes:** Synthetic fixtures may not reflect real balanced socket layouts; tests should focus parser correctness.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/topology/physical_package_id`
- **Purpose:** Physical package/socket ID for `cpu5`.
- **Important data:** `1`.
- **Dependencies/integration:** Primary package identity used alongside `package_cpus(_list)`.
- **Risks/study notes:** IDs can start at nonzero or be sparse across systems; avoid normalization assumptions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/topology/thread_siblings`
- **Purpose:** Hex SMT sibling mask for `cpu5`.
- **Important data:** `0000,20000020` -> siblings `5,29`.
- **Dependencies/integration:** Should correspond to `thread_siblings_list` and typically `core_cpus`.
- **Risks/study notes:** Critical for thread-per-core detection; bad parsing can misreport SMT topology.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu5/topology/thread_siblings_list`
- **Purpose:** List form of thread siblings for `cpu5`.
- **Important data:** `5,29`.
- **Dependencies/integration:** Final readable confirmation for SMT pairing in this test dataset.
- **Risks/study notes:** This is a high-signal field for guest vCPU placement logic; preserve exact list semantics in tests.

