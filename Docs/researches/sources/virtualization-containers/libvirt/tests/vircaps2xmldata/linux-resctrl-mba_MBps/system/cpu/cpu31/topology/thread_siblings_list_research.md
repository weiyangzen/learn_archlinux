# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/topology/thread_siblings_list

Source group: `group-030708-bb03163379e6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/topology/cluster_cpus`
- **Purpose:** Hex CPU mask for `cpu31`’s cluster membership in this sysfs fixture.
- **Important symbols/config:** `0000,80000080` (bitmap form; same membership as list file).
- **Dependencies:** Must align with `cluster_cpus_list` and parser logic that accepts comma-separated mask chunks.
- **Integration role:** Input to libvirt capability/topology translation tests (`vircaps2xml` path).
- **Risks:** Bitmap/list mismatch can cause false topology interpretation.
- **Study notes:** Compare with sibling files to confirm mask-to-list conversion behavior.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/topology/cluster_cpus_list`
- **Purpose:** Human-readable cluster CPU set for `cpu31`.
- **Important symbols/config:** `7,31` (two logical CPUs in the same cluster).
- **Dependencies:** Should be equivalent to `cluster_cpus` bitmap.
- **Integration role:** Exercises cpulist parser path (distinct from hex mask parser).
- **Risks:** Off-by-one CPU indexing bugs show up here.
- **Study notes:** Confirms non-contiguous pair membership.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/topology/cluster_id`
- **Purpose:** Numeric cluster identifier for `cpu31`.
- **Important symbols/config:** `130`.
- **Dependencies:** Interpreted with cluster CPU membership files.
- **Integration role:** Lets tests verify ID propagation into generated capability XML.
- **Risks:** ID collisions or ignored cluster IDs in parser.
- **Study notes:** High value suggests synthetic/test-specific topology, not necessarily physical hardware norm.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/topology/core_cpus`
- **Purpose:** Hex mask of CPUs in the same core as `cpu31`.
- **Important symbols/config:** `0000,80000080`.
- **Dependencies:** Must match `core_cpus_list` and `thread_siblings*`.
- **Integration role:** Validates core grouping extraction.
- **Risks:** Inconsistent core/thread grouping could break SMT topology inference.
- **Study notes:** Same mask as cluster/thread siblings implies 2-thread core view.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/topology/core_cpus_list`
- **Purpose:** Cpulist form of same-core membership.
- **Important symbols/config:** `7,31`.
- **Dependencies:** Equivalent to `core_cpus` bitmap.
- **Integration role:** Alternate input format for same semantic relation.
- **Risks:** Parser discrepancies between list and mask code paths.
- **Study notes:** Useful for regression checks on list parsing.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/topology/core_id`
- **Purpose:** Core identifier within package/die scope.
- **Important symbols/config:** `1`.
- **Dependencies:** Read alongside core membership files.
- **Integration role:** Maps logical CPU to core index in topology model.
- **Risks:** Duplicate/incorrect core IDs can collapse distinct cores.
- **Study notes:** Small ID with sparse CPU numbering reflects fixture abstraction.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/topology/core_siblings`
- **Purpose:** Hex mask of CPUs sharing package-level sibling domain.
- **Important symbols/config:** `aaaa,aaaaaaaa`.
- **Dependencies:** Must align with `core_siblings_list`, `die_cpus*`, `package_cpus*`.
- **Integration role:** Tests higher-level sibling-domain parsing.
- **Risks:** Bitmask width/ordering parsing errors are likely here.
- **Study notes:** Pattern indicates alternating CPUs enabled across a 48-CPU domain.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/topology/core_siblings_list`
- **Purpose:** List form of package/core sibling domain.
- **Important symbols/config:** `1,3,5,...,47` (odd CPUs only).
- **Dependencies:** Should equal `core_siblings` mask.
- **Integration role:** Confirms large cpulist range parsing and serialization.
- **Risks:** Range/list expansion bugs, truncation in long lists.
- **Study notes:** Explicitly encodes 24-member sibling set.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/topology/die_cpus`
- **Purpose:** Hex mask for CPUs in same die as `cpu31`.
- **Important symbols/config:** `aaaa,aaaaaaaa`.
- **Dependencies:** Consistent with `die_cpus_list` and `die_id`.
- **Integration role:** Die-level topology test input.
- **Risks:** If die parsing unsupported, data may silently map to package-level only.
- **Study notes:** Identical to core/package sibling domain in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/topology/die_cpus_list`
- **Purpose:** Cpulist for die membership.
- **Important symbols/config:** `1,3,5,...,47`.
- **Dependencies:** Equivalent to `die_cpus`.
- **Integration role:** Exercises list parser for die scope.
- **Risks:** Semantic confusion between die and package when sets are identical.
- **Study notes:** Fixture intentionally collapses domains to stress ID fields.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/topology/die_id`
- **Purpose:** Die identifier containing `cpu31`.
- **Important symbols/config:** `1`.
- **Dependencies:** Interacts with `die_cpus*` and package identifiers.
- **Integration role:** Used for NUMA/topology hierarchy construction in generated caps.
- **Risks:** Missing die ID handling on older kernels/tooling paths.
- **Study notes:** Same numeric value as `core_id`/`physical_package_id` in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/topology/package_cpus`
- **Purpose:** Hex mask for physical package CPU membership.
- **Important symbols/config:** `aaaa,aaaaaaaa`.
- **Dependencies:** Must match `package_cpus_list` and `physical_package_id`.
- **Integration role:** Socket/package scope source data for caps conversion.
- **Risks:** Wrong package mask affects pinning and cache domain reporting.
- **Study notes:** Equal to die/core_siblings mask, simplifying fixture hierarchy.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/topology/package_cpus_list`
- **Purpose:** List representation of package membership.
- **Important symbols/config:** `1,3,5,...,47`.
- **Dependencies:** Equivalent to `package_cpus`.
- **Integration role:** Validates package cpulist handling.
- **Risks:** Inconsistency with package mask would produce unstable test expectations.
- **Study notes:** Odd-only CPU membership pattern repeated across upper domains.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/topology/physical_package_id`
- **Purpose:** Socket/package ID for `cpu31`.
- **Important symbols/config:** `1`.
- **Dependencies:** Must correspond to `package_cpus*`.
- **Integration role:** Key ID field for package grouping in capability XML.
- **Risks:** Incorrect IDs can merge/split sockets incorrectly.
- **Study notes:** Important to verify this ID survives parser-to-XML transformation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/topology/thread_siblings`
- **Purpose:** Hex mask for SMT thread siblings of `cpu31`.
- **Important symbols/config:** `0000,80000080`.
- **Dependencies:** Should match `thread_siblings_list`, `core_cpus*`.
- **Integration role:** Validates hyperthread pair detection.
- **Risks:** Misread mask ordering breaks thread pairing logic.
- **Study notes:** Indicates 2-thread sibling set.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu31/topology/thread_siblings_list`
- **Purpose:** List form of SMT sibling membership.
- **Important symbols/config:** `7,31`.
- **Dependencies:** Equivalent to `thread_siblings` and consistent with same-core files.
- **Integration role:** Exercises cpulist parsing for SMT topology.
- **Risks:** Divergence from core files would indicate fixture corruption or parser bug.
- **Study notes:** Good anchor file for validating “CPU31 pairs with CPU7” expectation.

