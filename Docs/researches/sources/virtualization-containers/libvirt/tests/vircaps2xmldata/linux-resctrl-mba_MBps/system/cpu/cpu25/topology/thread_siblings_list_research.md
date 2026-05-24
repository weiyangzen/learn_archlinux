# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/topology/thread_siblings_list

Source group: `group-030659-579e92f0da96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/topology/cluster_cpus`
- **Purpose:** Encodes CPU25’s cluster membership as a hexadecimal cpumask fixture.
- **Important data/symbols:** `0000,02000002` (mask form).
- **Dependencies:** Paired with `cluster_cpus_list`; interpreted using Linux cpumask formatting rules.
- **Integration role:** Input to libvirt capability parsing tests (`vircaps2xml` fixture tree).
- **Risks:** Bit-order misunderstandings can cause wrong CPU set interpretation.
- **Study notes:** Cross-check with list form (`1,25`) to validate mask decoding.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/topology/cluster_cpus_list`
- **Purpose:** Human-readable cluster CPU list for CPU25.
- **Important data/symbols:** `1,25`.
- **Dependencies:** Should match `cluster_cpus` bitmask exactly.
- **Integration role:** Redundant representation used by parsers/tests that prefer list format.
- **Risks:** Divergence from mask file would indicate fixture inconsistency.
- **Study notes:** Indicates CPU25 is clustered with CPU1 (likely SMT/paired topology pattern in this dataset).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/topology/cluster_id`
- **Purpose:** Numeric cluster identifier for CPU25.
- **Important data/symbols:** `142`.
- **Dependencies:** Related to cluster CPU membership files.
- **Integration role:** Enables validation of cluster-level topology extraction.
- **Risks:** ID semantics are kernel/platform-defined; tests must not over-assume portability.
- **Study notes:** Treat as opaque label, not necessarily contiguous or small.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/topology/core_cpus`
- **Purpose:** Core-sharing CPU set in mask format.
- **Important data/symbols:** `0000,02000002`.
- **Dependencies:** Must align with `core_cpus_list` and `thread_siblings*`.
- **Integration role:** Verifies core/thread topology parsing for this CPU.
- **Risks:** Inconsistent with sibling files would break topology assumptions.
- **Study notes:** Same mask as cluster/thread siblings suggests 2-thread core in fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/topology/core_cpus_list`
- **Purpose:** List-format core CPU set.
- **Important data/symbols:** `1,25`.
- **Dependencies:** Mirror of `core_cpus`.
- **Integration role:** Used where list parsing is exercised in tests.
- **Risks:** List/mask mismatch can hide parser bugs if only one path is asserted.
- **Study notes:** Confirms CPU25 shares core with CPU1 in this synthetic environment.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/topology/core_id`
- **Purpose:** Logical core ID for CPU25.
- **Important data/symbols:** `7`.
- **Dependencies:** Interpreted alongside package/die/thread membership.
- **Integration role:** Supports generation/checking of CPU topology XML attributes.
- **Risks:** Core ID uniqueness is usually package-scoped; global assumptions are unsafe.
- **Study notes:** Use with `physical_package_id` to scope comparisons.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/topology/core_siblings`
- **Purpose:** Mask of CPUs considered core siblings at higher topology level (kernel naming).
- **Important data/symbols:** `aaaa,aaaaaaaa`.
- **Dependencies:** Must match `core_siblings_list`.
- **Integration role:** Exercises parser handling of wide multi-CPU masks.
- **Risks:** Hex mask width/comma grouping can be parsed incorrectly.
- **Study notes:** Pattern corresponds to alternating-bit CPUs in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/topology/core_siblings_list`
- **Purpose:** List-form representation of `core_siblings`.
- **Important data/symbols:** `1,3,5,...,47` (odd CPUs).
- **Dependencies:** Mirror of `core_siblings` mask.
- **Integration role:** Validates sibling-domain extraction in list mode.
- **Risks:** Long lists are prone to truncation/copy errors in fixtures.
- **Study notes:** Domain appears to be all odd-numbered logical CPUs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/topology/die_cpus`
- **Purpose:** Die-level CPU membership mask.
- **Important data/symbols:** `aaaa,aaaaaaaa`.
- **Dependencies:** Consistent with `die_cpus_list`; compared with package scope.
- **Integration role:** Enables die topology validation in capability conversion tests.
- **Risks:** If die/package masks are identical, code paths distinguishing levels may be weakly tested.
- **Study notes:** Here die set matches core/package sibling domain.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/topology/die_cpus_list`
- **Purpose:** List-form die CPU set.
- **Important data/symbols:** `1,3,5,...,47`.
- **Dependencies:** Mirror of `die_cpus`.
- **Integration role:** Supports list-based parser path for die membership.
- **Risks:** Same values as other hierarchy files can reduce negative-test coverage.
- **Study notes:** Suggests one die covering all odd CPUs in package 1 for this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/topology/die_id`
- **Purpose:** Die identifier for CPU25.
- **Important data/symbols:** `1`.
- **Dependencies:** Interacts with `die_cpus*` and package ID.
- **Integration role:** Used for topology node labeling in derived capabilities.
- **Risks:** ID meaning is local to package/platform.
- **Study notes:** Value parity with `physical_package_id` here does not imply general equality.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/topology/package_cpus`
- **Purpose:** Package-level CPU membership mask.
- **Important data/symbols:** `aaaa,aaaaaaaa`.
- **Dependencies:** Must match `package_cpus_list`; correlated with `physical_package_id`.
- **Integration role:** Provides socket/package affinity for capabilities output.
- **Risks:** Identical to die/core sibling masks may mask hierarchy distinctions.
- **Study notes:** Indicates package 1 contains odd CPUs only in this test dataset.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/topology/package_cpus_list`
- **Purpose:** List-format package CPU set.
- **Important data/symbols:** `1,3,5,...,47`.
- **Dependencies:** Mirror of `package_cpus`.
- **Integration role:** Alternative input form for package parsing logic.
- **Risks:** Manual fixture maintenance can desync with mask file.
- **Study notes:** Confirms package-level domain used repeatedly across topology files.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/topology/physical_package_id`
- **Purpose:** Physical socket/package ID for CPU25.
- **Important data/symbols:** `1`.
- **Dependencies:** Interpreted with package CPU membership files.
- **Integration role:** Core topology attribute expected in libvirt host capabilities.
- **Risks:** Treat as topology label, not necessarily ordinal across machines.
- **Study notes:** Useful key for grouping CPUs in generated XML.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/topology/thread_siblings`
- **Purpose:** Thread sibling mask (SMT peers) for CPU25.
- **Important data/symbols:** `0000,02000002`.
- **Dependencies:** Must match `thread_siblings_list`; should align with `core_cpus*`.
- **Integration role:** Critical for validating thread/core relationship extraction.
- **Risks:** Incorrect mask decoding directly breaks SMT topology in output.
- **Study notes:** Two-thread sibling set `{1,25}` in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu25/topology/thread_siblings_list`
- **Purpose:** List-format SMT sibling set.
- **Important data/symbols:** `1,25`.
- **Dependencies:** Mirror of `thread_siblings`.
- **Integration role:** Ensures list-based sibling parsing yields same topology as mask-based parsing.
- **Risks:** Any mismatch with `core_cpus_list` would indicate inconsistent core/thread modeling.
- **Study notes:** Consistent with core and cluster pairing, reinforcing fixture coherence.

