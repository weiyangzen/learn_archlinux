# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/topology/thread_siblings_list

Source group: `group-030785-75e370acd8fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/topology/cluster_cpus`
- **Purpose:** Sysfs-style cpumask for CPUs in the same cluster as `cpu41` in this fixture.
- **Important symbols/config:** `0200,00020000` (mask form), matching the list-form peer set `{17,41}`.
- **Dependencies:** Linux topology cpumask encoding conventions; parser that maps mask chunks correctly.
- **Integration role:** Input for libvirt `vircaps2xml` test data to validate cluster-level topology discovery.
- **Risks:** Misreading mask word order would produce wrong CPU IDs.
- **Study notes:** Validate against `cluster_cpus_list` for authoritative human-readable membership.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/topology/cluster_cpus_list`
- **Purpose:** Readable CPU list for cluster peers of `cpu41`.
- **Important symbols/config:** `17,41` (two logical CPUs share one cluster in this fixture slice).
- **Dependencies:** Must stay consistent with `cluster_cpus` mask.
- **Integration role:** Easier verification target for tests and debugging than raw mask.
- **Risks:** Divergence from mask file can hide parser bugs or create false test failures.
- **Study notes:** Also mirrors thread/core pairing in this dataset.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/topology/cluster_id`
- **Purpose:** Cluster identifier for `cpu41`.
- **Important symbols/config:** `128` (non-trivial ID, useful for testing non-small/non-sequential IDs).
- **Dependencies:** Kernel topology attribute availability/semantics.
- **Integration role:** Feeds cluster grouping logic in capabilities generation.
- **Risks:** Code assuming small or contiguous cluster IDs may break.
- **Study notes:** Good sentinel value to catch accidental normalization/reindexing.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/topology/core_cpus`
- **Purpose:** Cpumask for CPUs in the same core as `cpu41`.
- **Important symbols/config:** `0200,00020000`, same membership as `{17,41}`.
- **Dependencies:** SMT/core topology sysfs parsing.
- **Integration role:** Used to derive threads-per-core relationships in libvirt host capabilities.
- **Risks:** Parser confusion between `core_cpus` and `thread_siblings` aliases across kernels.
- **Study notes:** In this fixture, core and thread sibling sets intentionally coincide.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/topology/core_cpus_list`
- **Purpose:** Human-readable core peer list for `cpu41`.
- **Important symbols/config:** `17,41`.
- **Dependencies:** Must match `core_cpus`.
- **Integration role:** Cross-check for topology extraction correctness.
- **Risks:** Manual fixture edits can desynchronize list/mask.
- **Study notes:** Represents a 2-thread core layout.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/topology/core_id`
- **Purpose:** Core index within package/die context.
- **Important symbols/config:** `0`.
- **Dependencies:** Interpreted along with package/die IDs.
- **Integration role:** Helps libvirt build socket/die/core hierarchy.
- **Risks:** If paired CPU (`17`) doesn’t share this ID elsewhere, topology consistency breaks.
- **Study notes:** Indicates `cpu41` is sibling thread of core 0, not a unique core.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/topology/core_siblings`
- **Purpose:** Cpumask for all CPUs in same package scope (legacy naming in some kernels).
- **Important symbols/config:** `aaaa,aaaaaaaa` (pattern representing odd CPUs in this 48-CPU synthetic layout).
- **Dependencies:** Kernel ABI semantics for `core_siblings`.
- **Integration role:** Drives package-level sibling grouping in capabilities.
- **Risks:** Semantics changed/extended across kernel generations; names can be misleading.
- **Study notes:** Must align with `core_siblings_list`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/topology/core_siblings_list`
- **Purpose:** Readable sibling set for `core_siblings`.
- **Important symbols/config:** `1,3,5,...,47` (all odd logical CPUs).
- **Dependencies:** Consistency with mask and with die/package sibling files.
- **Integration role:** Validates higher-level grouping (package/die) seen by libvirt.
- **Risks:** Large enumerations are error-prone in hand-maintained fixtures.
- **Study notes:** Strong hint that this host model splits package threads by odd/even CPU numbering.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/topology/die_cpus`
- **Purpose:** Cpumask of CPUs in same die as `cpu41`.
- **Important symbols/config:** `aaaa,aaaaaaaa`.
- **Dependencies:** Die-level topology support in sysfs.
- **Integration role:** Enables validation of die-aware capability output.
- **Risks:** On platforms without die exposure, behavior differs; fixture may be over-specific.
- **Study notes:** Here die set equals package/core_siblings set, implying one die per package in this slice.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/topology/die_cpus_list`
- **Purpose:** Readable die membership list.
- **Important symbols/config:** `1,3,5,...,47`.
- **Dependencies:** Should match `die_cpus`.
- **Integration role:** Sanity-check data for parser and expected XML generation.
- **Risks:** Redundant representations can drift.
- **Study notes:** Same membership as package/core siblings in this dataset.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/topology/die_id`
- **Purpose:** Numeric die identifier for `cpu41`.
- **Important symbols/config:** `1`.
- **Dependencies:** Consumed with package/core IDs to build hierarchy.
- **Integration role:** Validates that libvirt preserves die identity in capabilities.
- **Risks:** Incorrect die ID handling can collapse multi-die topologies.
- **Study notes:** Pair with `physical_package_id=1` suggests die/package alignment here.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/topology/package_cpus`
- **Purpose:** Cpumask of CPUs in same physical package as `cpu41`.
- **Important symbols/config:** `aaaa,aaaaaaaa`.
- **Dependencies:** Package topology sysfs attribute.
- **Integration role:** Key input for socket/package counts in capabilities XML.
- **Risks:** Ambiguity between `core_siblings` and `package_cpus` on older/newer kernels.
- **Study notes:** Mirrors die/core_siblings in this test fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/topology/package_cpus_list`
- **Purpose:** Readable package membership.
- **Important symbols/config:** `1,3,5,...,47`.
- **Dependencies:** Must match `package_cpus`.
- **Integration role:** Human-verifiable package grouping used by expected capability shape.
- **Risks:** If this diverges from mask, test may fail for the wrong reason.
- **Study notes:** Confirms package contains odd-numbered logical CPUs only in this synthetic host view.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/topology/physical_package_id`
- **Purpose:** Package/socket identifier for `cpu41`.
- **Important symbols/config:** `1`.
- **Dependencies:** Combined with sibling masks to compute package topology.
- **Integration role:** Socket-level identity in libvirt host capabilities.
- **Risks:** Wrong ID distorts socket counts and NUMA/topology mapping downstream.
- **Study notes:** Consistent with `die_id=1` in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/topology/thread_siblings`
- **Purpose:** Cpumask for SMT thread siblings of `cpu41`.
- **Important symbols/config:** `0200,00020000` (pair `{17,41}`).
- **Dependencies:** Kernel thread topology export.
- **Integration role:** Determines threads-per-core for capabilities XML.
- **Risks:** Misinterpretation causes wrong SMT topology and guest pinning guidance issues.
- **Study notes:** Equivalent to `core_cpus` in this fixture, as expected on common x86 layouts.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu41/topology/thread_siblings_list`
- **Purpose:** Readable SMT sibling list for `cpu41`.
- **Important symbols/config:** `17,41`.
- **Dependencies:** Must remain synchronized with `thread_siblings`.
- **Integration role:** Simple oracle for validating sibling parsing logic.
- **Risks:** Inconsistency with mask can obscure whether parser or fixture is wrong.
- **Study notes:** Useful anchor when tracing `cpu41` relationships across all topology files.

