# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/topology/thread_siblings_list

Source group: `group-030862-bf00ecd2f034`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/topology/cluster_cpus`
- **Purpose:** Fixture for sysfs `cluster_cpus` mask for logical CPU 9.
- **Important value:** `0002,00000200` (hex mask form), matching CPUs `9,33`.
- **Dependencies/Integration:** Must stay consistent with `cluster_cpus_list`, `cluster_id`, and parser logic in libvirt topology capability tests.
- **Risks/Study notes:** Mask/list mismatch would cause false topology parsing behavior in `vircaps2xmldata` tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list for cluster membership of CPU 9.
- **Important value:** `9,33` (two SMT siblings grouped at cluster scope in this fixture).
- **Dependencies/Integration:** Should decode from `cluster_cpus` mask exactly.
- **Risks/Study notes:** Any drift from mask encoding can hide parser bugs or create spurious failures.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/topology/cluster_id`
- **Purpose:** Cluster identifier used by topology discovery.
- **Important value:** `136`.
- **Dependencies/Integration:** Interpreted alongside `cluster_cpus*`; helps libvirt build hierarchical CPU topology in capabilities XML.
- **Risks/Study notes:** Non-sequential/high IDs are valid in fixtures and useful to ensure code does not assume dense numbering.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/topology/core_cpus`
- **Purpose:** Core-level CPU mask for CPU 9.
- **Important value:** `0002,00000200`, same pairing as thread/cluster (`9,33`).
- **Dependencies/Integration:** Must align with `core_cpus_list`, `core_id`, and `thread_siblings*`.
- **Risks/Study notes:** Inconsistent core/thread grouping would break expected SMT topology modeling.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/topology/core_cpus_list`
- **Purpose:** Core-level CPU list representation.
- **Important value:** `9,33`.
- **Dependencies/Integration:** List form of `core_cpus`; consumed by test parsing paths that may prefer list or mask files.
- **Risks/Study notes:** Duplicate of thread siblings in this fixture emphasizes 2-thread core modeling.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/topology/core_id`
- **Purpose:** Core index for CPU 9.
- **Important value:** `4`.
- **Dependencies/Integration:** Combined with package/die IDs to place CPU in full topology hierarchy.
- **Risks/Study notes:** Core ID is local to package/die context; tests should not assume global uniqueness.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/topology/core_siblings`
- **Purpose:** Mask of CPUs sharing higher-level core-sibling domain (socket/die scope in Linux topology terms).
- **Important value:** `aaaa,aaaaaaaa`.
- **Dependencies/Integration:** Must match `core_siblings_list` and align with `die_cpus*`/`package_cpus*` in this fixture.
- **Risks/Study notes:** Pattern indicates odd CPUs only; good stress case for non-contiguous topology masks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/topology/core_siblings_list`
- **Purpose:** CPU list corresponding to `core_siblings`.
- **Important value:** `1,3,5,...,47` (all odd CPUs through 47).
- **Dependencies/Integration:** Equivalent to `die_cpus_list` and `package_cpus_list` here, implying one die/package domain for these odd CPUs.
- **Risks/Study notes:** Equality across multiple scope files is intentional fixture simplification; parsers must still treat scopes distinctly.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/topology/die_cpus`
- **Purpose:** Die-level CPU mask for CPU 9.
- **Important value:** `aaaa,aaaaaaaa`.
- **Dependencies/Integration:** Should decode to `die_cpus_list`; participates in die grouping when libvirt emits capabilities.
- **Risks/Study notes:** If parser assumes die masks differ from package/core-sibling masks, this fixture can expose that assumption.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/topology/die_cpus_list`
- **Purpose:** Die-level list form.
- **Important value:** `1,3,5,...,47`.
- **Dependencies/Integration:** Cross-check target for `die_cpus` mask parsing.
- **Risks/Study notes:** Large sibling domains test scaling beyond tiny CPU sets.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/topology/die_id`
- **Purpose:** Die identifier for CPU 9.
- **Important value:** `1`.
- **Dependencies/Integration:** Interacts with `physical_package_id` and die CPU sets in topology hierarchy generation.
- **Risks/Study notes:** Simple numeric value, but still important for stable XML comparison in tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/topology/package_cpus`
- **Purpose:** Package/socket-level CPU mask.
- **Important value:** `aaaa,aaaaaaaa`.
- **Dependencies/Integration:** Must match `package_cpus_list`; used when capabilities report socket membership.
- **Risks/Study notes:** Same mask as die/core-siblings suggests fixture models a die ~= package subset for odd CPUs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/topology/package_cpus_list`
- **Purpose:** Package-level list form.
- **Important value:** `1,3,5,...,47`.
- **Dependencies/Integration:** Equivalent list counterpart to `package_cpus`.
- **Risks/Study notes:** Critical for tests that read list files rather than masks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/topology/physical_package_id`
- **Purpose:** Socket/package ID for CPU 9.
- **Important value:** `1`.
- **Dependencies/Integration:** Used with `package_cpus*` and `die_id` when building socket topology in capabilities XML.
- **Risks/Study notes:** Package ID must remain coherent with package CPU membership across all CPUs in fixture set.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/topology/thread_siblings`
- **Purpose:** SMT thread-sibling mask for CPU 9.
- **Important value:** `0002,00000200`.
- **Dependencies/Integration:** Must match `thread_siblings_list`; often compared against `core_cpus*`.
- **Risks/Study notes:** Key signal for hyperthreading topology; parser regressions here affect vCPU pinning/capability interpretation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/topology/thread_siblings_list`
- **Purpose:** SMT sibling list form.
- **Important value:** `9,33`.
- **Dependencies/Integration:** List equivalent of `thread_siblings`; should stay consistent with `core_cpus_list` in this topology model.
- **Risks/Study notes:** Small pair makes expected behavior explicit; good anchor for validating mask-to-list conversion logic.

