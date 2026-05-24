# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu43/topology/thread_siblings_list

Source group: `group-030799-d2ea21483178`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu43/topology/cluster_cpus`
- **Purpose:** Sysfs-style cpumask fixture for CPUs in `cpu43`’s cluster.
- **Important data:** `0800,00080000` (hex mask form).
- **Dependencies/Integration:** Must match `cluster_cpus_list` (`19,43`); consumed by libvirt capability/topology parsing tests.
- **Risks/Study notes:** Mask/list mismatch would break parser validation; good case for testing comma-separated multiword cpumask decoding.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu43/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list for the same cluster scope.
- **Important data:** `19,43`.
- **Dependencies/Integration:** Paired with `cluster_cpus` bitmap; should align with `core_cpus_list` and `thread_siblings_list` in this fixture.
- **Risks/Study notes:** Critical for cross-checking mask-to-list conversion logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu43/topology/cluster_id`
- **Purpose:** Numeric cluster identifier for `cpu43`.
- **Important data:** `134`.
- **Dependencies/Integration:** Used with cluster CPU masks/lists to model cluster grouping in topology extraction.
- **Risks/Study notes:** Nontrivial ID value helps ensure code does not assume small/contiguous cluster IDs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu43/topology/core_cpus`
- **Purpose:** Core-level cpumask for CPUs sharing `cpu43`’s core.
- **Important data:** `0800,00080000`.
- **Dependencies/Integration:** Should map exactly to `core_cpus_list` (`19,43`) and `thread_siblings`.
- **Risks/Study notes:** Verifies that core membership and SMT sibling parsing are consistent.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu43/topology/core_cpus_list`
- **Purpose:** List form of core siblings for `cpu43`.
- **Important data:** `19,43`.
- **Dependencies/Integration:** Must stay in sync with `core_cpus` mask and `thread_siblings_list`.
- **Risks/Study notes:** Small 2-CPU list is a direct SMT test case.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu43/topology/core_id`
- **Purpose:** Core index within package/die context.
- **Important data:** `3`.
- **Dependencies/Integration:** Interpreted alongside `core_cpus*` and package/die IDs by topology assembly.
- **Risks/Study notes:** Parser must treat as identifier, not CPU number.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu43/topology/core_siblings`
- **Purpose:** Package-level sibling cpumask for `cpu43`.
- **Important data:** `aaaa,aaaaaaaa`.
- **Dependencies/Integration:** Must match `core_siblings_list` (odd CPUs `1..47`).
- **Risks/Study notes:** Patterned hex (`a`) is useful to catch bit-order/word-order bugs in cpumask parsing.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu43/topology/core_siblings_list`
- **Purpose:** List form of package-level siblings.
- **Important data:** `1,3,5,...,47` (all odd logical CPUs in this package slice).
- **Dependencies/Integration:** Must correspond to `core_siblings`, `die_cpus_list`, and `package_cpus_list`.
- **Risks/Study notes:** Long enumerated list exercises list parser and ordering assumptions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu43/topology/die_cpus`
- **Purpose:** Die-level cpumask containing `cpu43`.
- **Important data:** `aaaa,aaaaaaaa`.
- **Dependencies/Integration:** Mirrors package/core-sibling scope in this fixture; aligns with `die_cpus_list`.
- **Risks/Study notes:** Equality with package mask indicates single-die package scenario in sample data.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu43/topology/die_cpus_list`
- **Purpose:** Die-level CPU list.
- **Important data:** `1,3,5,...,47`.
- **Dependencies/Integration:** Paired with `die_cpus`; should be consistent with `package_cpus_list`.
- **Risks/Study notes:** Redundant-scope files are useful for testing that libvirt handles kernel topology variants uniformly.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu43/topology/die_id`
- **Purpose:** Die identifier for `cpu43`.
- **Important data:** `1`.
- **Dependencies/Integration:** Used together with `die_cpus*` and `physical_package_id`.
- **Risks/Study notes:** Distinct file ensures parser supports die-aware topologies.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu43/topology/package_cpus`
- **Purpose:** Physical package cpumask for `cpu43`.
- **Important data:** `aaaa,aaaaaaaa`.
- **Dependencies/Integration:** Must match `package_cpus_list`; in this fixture, same membership as `die_cpus`.
- **Risks/Study notes:** Validates package-level extraction path even when identical to die/core_siblings scope.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu43/topology/package_cpus_list`
- **Purpose:** List form of package membership.
- **Important data:** `1,3,5,...,47`.
- **Dependencies/Integration:** Cross-check partner of `package_cpus`; supports capability XML generation tests.
- **Risks/Study notes:** Good fixture for ensuring stable serialization of larger CPU sets.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu43/topology/physical_package_id`
- **Purpose:** Socket/package ID for `cpu43`.
- **Important data:** `1`.
- **Dependencies/Integration:** Combined with package/die/core files to reconstruct hierarchy.
- **Risks/Study notes:** Must not be conflated with `die_id` or `core_id`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu43/topology/thread_siblings`
- **Purpose:** SMT thread sibling cpumask for `cpu43`.
- **Important data:** `0800,00080000`.
- **Dependencies/Integration:** Equivalent membership to `core_cpus` in this sample; paired with `thread_siblings_list`.
- **Risks/Study notes:** Confirms that thread-sibling parsing and core-level parsing yield consistent pairs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu43/topology/thread_siblings_list`
- **Purpose:** List form of SMT siblings.
- **Important data:** `19,43`.
- **Dependencies/Integration:** Must align with `thread_siblings` bitmap and `core_cpus_list`.
- **Risks/Study notes:** Key assertion point for topology consumers expecting 2-way SMT sibling groups.

