# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/topology/thread_siblings_list

Source group: `group-030610-032f0982e517`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/topology/cluster_cpus`
- **Purpose:** Fixture value for kernel-style CPU mask of CPUs in `cpu19`’s cluster.
- **Important symbols/config:** `0800,00080000` (hex mask format, split by comma chunks).
- **Dependencies:** Must align with `cluster_cpus_list` and with parser logic in libvirt test code.
- **Integration role:** Input to capability/topology synthesis in `vircaps2xml` test dataset.
- **Risks:** Mask/list mismatch would cause wrong cluster topology expectations.
- **Study notes:** This mask corresponds to a 2-CPU grouping also reflected as `19,43`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/topology/cluster_cpus_list`
- **Purpose:** Human-readable cpulist companion to `cluster_cpus`.
- **Important symbols/config:** `19,43`.
- **Dependencies:** Must be semantically equivalent to `cluster_cpus` mask.
- **Integration role:** Used by tests/code paths that consume cpulist instead of raw mask.
- **Risks:** Off-by-one CPU indexing errors if mask/list are edited independently.
- **Study notes:** Indicates `cpu19` clustered with `cpu43` only.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/topology/cluster_id`
- **Purpose:** Fixture for cluster numeric identifier of `cpu19`.
- **Important symbols/config:** `134`.
- **Dependencies:** Interpreted with cluster CPU membership files.
- **Integration role:** Lets tests validate ID extraction and serialization.
- **Risks:** ID may look arbitrary; assumptions of contiguous/low IDs would be fragile.
- **Study notes:** Keep treated as opaque topology ID.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/topology/core_cpus`
- **Purpose:** CPU mask for CPUs sharing `cpu19`’s core.
- **Important symbols/config:** `0800,00080000`.
- **Dependencies:** Must match `core_cpus_list`, `thread_siblings`, `thread_siblings_list`.
- **Integration role:** Confirms SMT/thread mapping in synthetic host topology.
- **Risks:** Inconsistency across core/thread files can break parser expectations.
- **Study notes:** Same 2-CPU set as cluster/thread for this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/topology/core_cpus_list`
- **Purpose:** Cpulist form of core membership.
- **Important symbols/config:** `19,43`.
- **Dependencies:** Pair file for `core_cpus`.
- **Integration role:** Alternate representation path in tests.
- **Risks:** Divergence from mask representation.
- **Study notes:** Suggests 2-way SMT core.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/topology/core_id`
- **Purpose:** Core index for `cpu19`.
- **Important symbols/config:** `3`.
- **Dependencies:** Meaningful only with package/die context.
- **Integration role:** Topology node labeling in capability XML generation tests.
- **Risks:** If test logic assumes globally unique core IDs, package-scoped IDs could confuse it.
- **Study notes:** Likely package-local/core-local identifier.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/topology/core_siblings`
- **Purpose:** Mask of CPUs considered core siblings at higher topology scope.
- **Important symbols/config:** `aaaa,aaaaaaaa`.
- **Dependencies:** Must match `core_siblings_list`; correlated with die/package CPU sets here.
- **Integration role:** Validates sibling-mask parsing for broader shared domain.
- **Risks:** Hex mask decoding errors (chunk order/bit order) can silently mis-map CPUs.
- **Study notes:** Represents a large odd-CPU set, not just SMT sibling pair.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/topology/core_siblings_list`
- **Purpose:** Cpulist view of `core_siblings`.
- **Important symbols/config:** `1,3,5,...,47` (odd CPUs only, 24 entries).
- **Dependencies:** Equivalent to `core_siblings` mask.
- **Integration role:** Test coverage for cpulist parser.
- **Risks:** Manual edits are error-prone due to long enumerations.
- **Study notes:** Same set repeats in die/package files, indicating aligned domains in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/topology/die_cpus`
- **Purpose:** CPU mask for die containing `cpu19`.
- **Important symbols/config:** `aaaa,aaaaaaaa`.
- **Dependencies:** Must match `die_cpus_list` and likely package-level files in this dataset.
- **Integration role:** Die topology input for host capability generation tests.
- **Risks:** If die granularity differs on real hardware, fixture-specific assumptions may not generalize.
- **Study notes:** Here die set equals core_siblings/package set.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/topology/die_cpus_list`
- **Purpose:** Cpulist form of die membership.
- **Important symbols/config:** `1,3,5,...,47`.
- **Dependencies:** Pair for `die_cpus`.
- **Integration role:** Supports list-based parsing code paths.
- **Risks:** Long static lists can drift from mask during fixture maintenance.
- **Study notes:** Indicates die includes all odd-numbered logical CPUs in shown range.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/topology/die_id`
- **Purpose:** Die identifier for `cpu19`.
- **Important symbols/config:** `1`.
- **Dependencies:** Interacts with `physical_package_id` and die CPU sets.
- **Integration role:** Enables validation of die ID extraction.
- **Risks:** Code assuming die IDs start at 0 could regress on this fixture.
- **Study notes:** Simple scalar ID; treat as opaque.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/topology/package_cpus`
- **Purpose:** CPU mask for physical package/socket containing `cpu19`.
- **Important symbols/config:** `aaaa,aaaaaaaa`.
- **Dependencies:** Must match `package_cpus_list`; consistent with package ID.
- **Integration role:** Socket-level topology input in test host model.
- **Risks:** Equal die/package sets may hide bugs in code that should distinguish levels.
- **Study notes:** In this fixture, package scope appears identical to die scope.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/topology/package_cpus_list`
- **Purpose:** Cpulist companion to `package_cpus`.
- **Important symbols/config:** `1,3,5,...,47`.
- **Dependencies:** Must decode to same set as package mask.
- **Integration role:** List-based package topology validation.
- **Risks:** Repetition across files can invite copy/paste mistakes undetected by weak tests.
- **Study notes:** Odd-only set likely models one socket subset in this synthetic system.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/topology/physical_package_id`
- **Purpose:** Physical socket/package ID for `cpu19`.
- **Important symbols/config:** `1`.
- **Dependencies:** Contextualized by `package_cpus*`.
- **Integration role:** Socket labeling in generated capabilities XML.
- **Risks:** Ambiguity between logical package numbering and physical IDs if code conflates them.
- **Study notes:** Matches `die_id` in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/topology/thread_siblings`
- **Purpose:** Mask for hardware threads (SMT siblings) of `cpu19`.
- **Important symbols/config:** `0800,00080000`.
- **Dependencies:** Must equal `thread_siblings_list`; consistent with core membership.
- **Integration role:** Validates thread-topology parsing and mapping.
- **Risks:** Wrong sibling mapping affects vCPU pinning and topology exposure logic in higher layers.
- **Study notes:** 2-thread sibling pair implied.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu19/topology/thread_siblings_list`
- **Purpose:** Cpulist for thread sibling relationship.
- **Important symbols/config:** `19,43`.
- **Dependencies:** Companion to `thread_siblings`; should match `core_cpus_list`.
- **Integration role:** Readable sibling representation for tests.
- **Risks:** If only one of thread/core files changes, fixture coherence breaks.
- **Study notes:** Confirms `cpu19` hyperthread pair with `cpu43`.

