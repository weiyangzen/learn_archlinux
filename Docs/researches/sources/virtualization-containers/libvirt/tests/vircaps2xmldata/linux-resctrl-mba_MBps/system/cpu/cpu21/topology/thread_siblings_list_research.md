# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/topology/thread_siblings_list

Source group: `group-030631-b6986f6ef8e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/topology/cluster_cpus`
- **Purpose:** Fixture for `/sys/.../topology/cluster_cpus` of logical CPU 21.
- **Important data:** `2000,00200000` (hex cpumask) aligns with CPUs `21,45`.
- **Dependencies:** Must match `cluster_cpus_list`, and stay consistent with core/thread sibling masks.
- **Integration role:** Used by libvirt capability parsing tests to validate mask-based topology decoding.
- **Risk/study note:** Mask/list drift would cause false topology interpretation failures.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list for the same cluster domain.
- **Important data:** `21,45`.
- **Dependencies:** Must correspond exactly to `cluster_cpus` bitmask.
- **Integration role:** Cross-check path for parsers that prefer `_list` format over hex masks.
- **Risk/study note:** Any mismatch with mask variant is a high-value regression signal in tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/topology/cluster_id`
- **Purpose:** Numeric cluster identifier for CPU 21.
- **Important data:** `138`.
- **Dependencies:** Should be coherent with other CPUs in same cluster fixture.
- **Integration role:** Lets test logic verify per-CPU grouping by cluster ID.
- **Risk/study note:** IDs are platform-specific; tests should treat them as fixture truth, not universal meaning.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/topology/core_cpus`
- **Purpose:** Core-level cpumask for CPU 21.
- **Important data:** `2000,00200000` (same pair as cluster/thread here).
- **Dependencies:** Must match `core_cpus_list` and `thread_siblings*`.
- **Integration role:** Validates SMT/core grouping extraction from sysfs-style data.
- **Risk/study note:** Equality with thread mask implies 2-thread core in this fixture; parser assumptions should stay flexible.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/topology/core_cpus_list`
- **Purpose:** List-form core membership for CPU 21.
- **Important data:** `21,45`.
- **Dependencies:** Paired with `core_cpus` mask and `core_id`.
- **Integration role:** Supports parser branches expecting comma/range lists.
- **Risk/study note:** Inconsistency with mask or thread list would break topology normalization checks.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/topology/core_id`
- **Purpose:** Core index within package/die context.
- **Important data:** `5`.
- **Dependencies:** Should align with all CPUs sharing this core mask/list.
- **Integration role:** Used when libvirt synthesizes CPU topology hierarchy in capabilities XML.
- **Risk/study note:** Core numbering schemes vary across hosts; fixture-specific only.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/topology/core_siblings`
- **Purpose:** Package-level sibling mask as exposed for this CPU.
- **Important data:** `aaaa,aaaaaaaa` (pattern indicates many alternating logical CPUs).
- **Dependencies:** Must match `core_siblings_list`, `die_cpus*`, and `package_cpus*` in this fixture.
- **Integration role:** Exercises parser handling of wide, multi-word masks.
- **Risk/study note:** Hex pattern readability is low; list files are critical for sanity checks.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/topology/core_siblings_list`
- **Purpose:** Expanded sibling list for `core_siblings`.
- **Important data:** `1,3,5,...,47` (odd-numbered logical CPUs).
- **Dependencies:** Must map to `aaaa,aaaaaaaa` exactly.
- **Integration role:** Verifies conversion between list and mask representations in test code.
- **Risk/study note:** Off-by-one CPU indexing bugs are likely here if parser uses wrong base.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/topology/die_cpus`
- **Purpose:** Die-level cpumask for CPU 21.
- **Important data:** `aaaa,aaaaaaaa`.
- **Dependencies:** Should be consistent with `die_cpus_list`, `die_id`, and package scope files.
- **Integration role:** Tests die-topology parsing path separately from core/thread.
- **Risk/study note:** If die and package masks are identical (as here), code must still preserve distinct hierarchy labels.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/topology/die_cpus_list`
- **Purpose:** List-form die membership.
- **Important data:** `1,3,5,...,47`.
- **Dependencies:** Mirrors `die_cpus`; also aligned with package/core sibling domain in this dataset.
- **Integration role:** Validates list parser for die scope.
- **Risk/study note:** Repeated identical domains across files can hide copy/paste errors unless all links are checked.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/topology/die_id`
- **Purpose:** Die identifier containing CPU 21.
- **Important data:** `1`.
- **Dependencies:** Should agree with other CPUs in same die fixture.
- **Integration role:** Feeds hierarchical topology node assignment.
- **Risk/study note:** Non-zero die ID confirms multi-die indexing behavior is part of fixture surface.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/topology/package_cpus`
- **Purpose:** Physical package cpumask for CPU 21.
- **Important data:** `aaaa,aaaaaaaa`.
- **Dependencies:** Must match `package_cpus_list` and `physical_package_id`.
- **Integration role:** Tests socket/package membership parsing.
- **Risk/study note:** Same mask as die/core-siblings in fixture; parser must rely on file semantic, not uniqueness.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/topology/package_cpus_list`
- **Purpose:** List-form package membership.
- **Important data:** `1,3,5,...,47`.
- **Dependencies:** Equivalent to `package_cpus` mask.
- **Integration role:** Alternate representation for package topology ingestion.
- **Risk/study note:** Large explicit lists are easy to truncate accidentally during fixture edits.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/topology/physical_package_id`
- **Purpose:** Socket/package numeric ID.
- **Important data:** `1`.
- **Dependencies:** Should map to the same domain as `package_cpus*`.
- **Integration role:** Used by libvirt when generating host CPU socket topology.
- **Risk/study note:** Host-dependent numbering; correctness is internal consistency, not absolute value.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/topology/thread_siblings`
- **Purpose:** SMT thread sibling mask for CPU 21.
- **Important data:** `2000,00200000`.
- **Dependencies:** Must equal `thread_siblings_list` and be coherent with `core_cpus*`.
- **Integration role:** Validates sibling-thread extraction for capability XML topology fields.
- **Risk/study note:** Critical for SMT-aware scheduling features; small mask errors have outsized behavioral impact.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu21/topology/thread_siblings_list`
- **Purpose:** List-form SMT siblings.
- **Important data:** `21,45`.
- **Dependencies:** Pair for `thread_siblings` mask, and expected to match core membership in this fixture.
- **Integration role:** Ensures parsers handling list format produce same logical pairing as mask format.
- **Risk/study note:** Good probe for endian/bit-order bugs when converting cpumasks to CPU IDs.

