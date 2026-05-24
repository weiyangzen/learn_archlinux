# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/thread_siblings_list

Source group: `group-030596-2467f1bf8bb8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/cluster_cpus](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/cluster_cpus)
- **Purpose:** Hex CPU mask for CPU17’s cluster membership in the sysfs-topology fixture.
- **Important value:** `0200,00020000` (mask form), matching CPUs `17,41`.
- **Dependencies:** Paired with `cluster_cpus_list`; consumed by topology parsing in `vircaps2xml` tests.
- **Integration role:** Validates mask-format parsing for cluster scope.
- **Risks/study notes:** Must stay consistent with list form; parser bugs can appear if mask word ordering is interpreted incorrectly.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/cluster_cpus_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/cluster_cpus_list)
- **Purpose:** Human-readable CPU list for cluster membership.
- **Important value:** `17,41` (two logical CPUs in same cluster).
- **Dependencies:** Cross-check target for `cluster_cpus` mask.
- **Integration role:** Ensures list parsing path yields same topology as bitmask path.
- **Risks/study notes:** Drift from `cluster_cpus` would create ambiguous expected topology in tests.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/cluster_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/cluster_id)
- **Purpose:** Numeric cluster identifier for CPU17.
- **Important value:** `128`.
- **Dependencies:** Interpreted alongside `cluster_cpus*`.
- **Integration role:** Lets capability-generation logic emit stable cluster grouping identifiers.
- **Risks/study notes:** ID is topology-local/opaque; avoid assuming global ordering semantics from this fixture alone.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/core_cpus](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/core_cpus)
- **Purpose:** Hex CPU mask for CPUs sharing CPU17’s core.
- **Important value:** `0200,00020000` (same pair `17,41`).
- **Dependencies:** Should match `core_cpus_list` and `thread_siblings`.
- **Integration role:** Verifies core-level sibling detection.
- **Risks/study notes:** Reuse of same mask across core/thread files implies SMT pairing; parser must not conflate hierarchy labels.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/core_cpus_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/core_cpus_list)
- **Purpose:** List form of core-sharing CPUs.
- **Important value:** `17,41`.
- **Dependencies:** Consistency check partner for `core_cpus`.
- **Integration role:** Supports tests for list parser and sibling expansion.
- **Risks/study notes:** Any mismatch with `thread_siblings_list` would indicate inconsistent fixture semantics.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/core_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/core_id)
- **Purpose:** Core index for CPU17 within its package/die context.
- **Important value:** `0`.
- **Dependencies:** Interpreted with `core_cpus*`, `die_id`, `physical_package_id`.
- **Integration role:** Used when producing per-core topology nodes in capabilities XML.
- **Risks/study notes:** `core_id` is not globally unique; consumers must scope by package/die.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/core_siblings](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/core_siblings)
- **Purpose:** Hex mask of CPUs in the same physical package domain (legacy naming in sysfs).
- **Important value:** `aaaa,aaaaaaaa` (pattern corresponding to odd CPUs 1..47).
- **Dependencies:** Must match `core_siblings_list`; overlaps semantics with `package_cpus`.
- **Integration role:** Exercises wide-mask parsing beyond 2-CPU SMT pairs.
- **Risks/study notes:** Synthetic-looking odd-only mask is test-specific; do not generalize as typical production topology.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/core_siblings_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/core_siblings_list)
- **Purpose:** List form of `core_siblings` package-level set.
- **Important value:** `1,3,5,...,47` (all odd logical CPUs).
- **Dependencies:** Should equal `die_cpus_list` and `package_cpus_list` in this fixture.
- **Integration role:** Confirms parser handles long comma-separated CPU lists.
- **Risks/study notes:** Strong coupling across three topology scopes can hide bugs that only appear when scopes differ on real hardware.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/die_cpus](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/die_cpus)
- **Purpose:** Hex mask of CPUs in CPU17’s die.
- **Important value:** `aaaa,aaaaaaaa`.
- **Dependencies:** Must match `die_cpus_list`.
- **Integration role:** Verifies die-level mask import for capabilities generation.
- **Risks/study notes:** Same value as package/core-siblings in this fixture reduces differentiation among hierarchy levels.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/die_cpus_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/die_cpus_list)
- **Purpose:** List form of die membership.
- **Important value:** `1,3,5,...,47`.
- **Dependencies:** Counterpart to `die_cpus`; compare with package/core sibling lists.
- **Integration role:** Tests die-scope list parsing and normalization.
- **Risks/study notes:** If code assumes die != package, this fixture may not catch that class of bug.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/die_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/die_id)
- **Purpose:** Die identifier for CPU17.
- **Important value:** `1`.
- **Dependencies:** Interacts with `die_cpus*`, package ID, and core ID during topology assembly.
- **Integration role:** Enables per-die grouping in generated capabilities.
- **Risks/study notes:** ID scope is package-local on many systems; consumers should avoid assuming machine-global uniqueness.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/package_cpus](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/package_cpus)
- **Purpose:** Hex mask of CPUs in CPU17’s physical package/socket.
- **Important value:** `aaaa,aaaaaaaa`.
- **Dependencies:** Must align with `package_cpus_list` and `physical_package_id`.
- **Integration role:** Validates package-level topology ingestion.
- **Risks/study notes:** Identical die/package masks in fixture are valid for this synthetic case but not universal.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/package_cpus_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/package_cpus_list)
- **Purpose:** List representation of package membership.
- **Important value:** `1,3,5,...,47`.
- **Dependencies:** Paired with `package_cpus`; compared against die/core-sibling sets.
- **Integration role:** Supports parsing checks for expanded package lists in test conversion path.
- **Risks/study notes:** Repeated identical scopes can reduce test sensitivity to hierarchy-specific regressions.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/physical_package_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/physical_package_id)
- **Purpose:** Socket/package ID for CPU17.
- **Important value:** `1`.
- **Dependencies:** Correlates with `package_cpus*`.
- **Integration role:** Used for package node labeling in capability XML.
- **Risks/study notes:** Package IDs may be sparse/non-zero-based; code should treat as labels, not array indices.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/thread_siblings](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/thread_siblings)
- **Purpose:** Hex mask for SMT thread siblings of CPU17.
- **Important value:** `0200,00020000` (threads `17` and `41`).
- **Dependencies:** Should match `thread_siblings_list` and generally `core_cpus`.
- **Integration role:** Validates thread-level topology extraction for hyperthreading awareness.
- **Risks/study notes:** If parser collapses thread/core distinctions incorrectly, scheduling/capability output can be wrong.

### [sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/thread_siblings_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu17/topology/thread_siblings_list)
- **Purpose:** List form of SMT sibling set.
- **Important value:** `17,41`.
- **Dependencies:** Paired with `thread_siblings`; semantically tied to `core_cpus_list`.
- **Integration role:** Ensures list-based sibling parsing reproduces expected SMT pairs.
- **Risks/study notes:** Small two-item list is good for precision checks but does not stress multi-thread-per-core edge cases.

