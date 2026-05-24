# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/topology/thread_siblings_list

Source group: `group-030547-8e9d51f73246`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/topology/cluster_cpus`
- **Purpose:** Fixture for `cpu10`’s cluster CPU mask in sysfs-style hex bitmap format.
- **Important value:** `0004,00000400` (maps to CPUs `10` and `34`).
- **Dependencies:** Should match `cluster_cpus_list`; also aligns with this dataset’s thread/core pairing.
- **Integration role:** Parsed by libvirt test code when reconstructing host CPU topology for `vircaps2xml` expectations.
- **Risks:** Bitmap/list mismatch would cause topology derivation or golden XML comparison failures.
- **Study note:** Two-CPU mask suggests sibling pairing across logical CPU index ranges.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/topology/cluster_cpus_list`
- **Purpose:** Human-readable list form of `cluster_cpus`.
- **Important value:** `10,34`.
- **Dependencies:** Must be equivalent to `cluster_cpus` bitmap.
- **Integration role:** Validates parser handling of list-style topology files alongside bitmap files.
- **Risks:** Divergence from bitmap can create ambiguous or flaky topology assertions.
- **Study note:** Confirms cluster granularity here is exactly the two sibling threads.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/topology/cluster_id`
- **Purpose:** Cluster identifier for `cpu10`.
- **Important value:** `16`.
- **Dependencies:** Interpreted with cluster membership files (`cluster_cpus*`).
- **Integration role:** Helps shape hierarchical CPU topology in generated capabilities data.
- **Risks:** If ID conflicts with membership, topology grouping may be inconsistent.
- **Study note:** Distinct ID indicates explicit cluster modeling in this kernel fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/topology/core_cpus`
- **Purpose:** Core-level CPU bitmap for `cpu10`.
- **Important value:** `0004,00000400` (same pair: `10,34`).
- **Dependencies:** Must match `core_cpus_list`; expected to align with `thread_siblings*`.
- **Integration role:** Drives core/thread topology emitted by test conversion logic.
- **Risks:** Inconsistent core/thread files can break assumptions about SMT relationships.
- **Study note:** Core membership equals thread-sibling set in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/topology/core_cpus_list`
- **Purpose:** List representation of core membership.
- **Important value:** `10,34`.
- **Dependencies:** Equivalent to `core_cpus`.
- **Integration role:** Supports parser coverage of alternate sysfs encoding.
- **Risks:** Parser bugs may surface if list and bitmap are not strictly synchronized.
- **Study note:** Reinforces 2-thread core model for this logical CPU.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/topology/core_id`
- **Purpose:** Numeric core identifier for `cpu10`.
- **Important value:** `8`.
- **Dependencies:** Used with `core_cpus*` to map ID→membership.
- **Integration role:** Contributes to stable topology IDs in expected capabilities XML.
- **Risks:** ID reuse/collision across fixture CPUs could distort grouping.
- **Study note:** Core ID differs from cluster ID, indicating separate hierarchy labels.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/topology/core_siblings`
- **Purpose:** Package-level sibling bitmap visible from `cpu10`.
- **Important value:** `5555,55555555` (even CPUs `0..46`).
- **Dependencies:** Must match `core_siblings_list`; also mirrors `die_cpus`/`package_cpus` in this fixture.
- **Integration role:** Defines which CPUs share the same physical package/socket scope.
- **Risks:** Broad-scope mask errors strongly impact socket topology in output XML.
- **Study note:** Pattern indicates only even-numbered logical CPUs are represented in this dataset slice.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/topology/core_siblings_list`
- **Purpose:** List form of `core_siblings`.
- **Important value:** `0,2,4,...,46`.
- **Dependencies:** Equivalent to `core_siblings` bitmap.
- **Integration role:** Confirms package-sibling parsing from list format.
- **Risks:** Any omission/addition changes inferred socket CPU set.
- **Study note:** Same membership repeats at die/package scope files, implying single-die single-package fixture shape.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/topology/die_cpus`
- **Purpose:** Die-level CPU bitmap for `cpu10`.
- **Important value:** `5555,55555555`.
- **Dependencies:** Must match `die_cpus_list`; aligns with package/core-sibling scope here.
- **Integration role:** Drives die topology emission where kernel exposes die information.
- **Risks:** If die mask differs unexpectedly from package mask, tests may need explicit multi-die expectations.
- **Study note:** Identical to package mask suggests one die in package for this synthetic host.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/topology/die_cpus_list`
- **Purpose:** List counterpart of `die_cpus`.
- **Important value:** `0,2,4,...,46`.
- **Dependencies:** Equivalent to `die_cpus`.
- **Integration role:** Ensures list parser path reproduces die membership accurately.
- **Risks:** Drift versus bitmap can mislead die-level grouping checks.
- **Study note:** Repeated even-CPU set is a key invariant across topology scope files.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/topology/die_id`
- **Purpose:** Die identifier for `cpu10`.
- **Important value:** `0`.
- **Dependencies:** Interpreted with `die_cpus*` and package ID fields.
- **Integration role:** Supports die node labeling in capabilities topology.
- **Risks:** Non-unique or inconsistent die IDs can break hierarchical mapping.
- **Study note:** `0` is consistent with a single-die fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/topology/package_cpus`
- **Purpose:** Physical package CPU bitmap.
- **Important value:** `5555,55555555`.
- **Dependencies:** Must match `package_cpus_list`; coherent with `physical_package_id`.
- **Integration role:** Central input for socket-level topology in test-generated capabilities XML.
- **Risks:** Incorrect package mask causes major socket-count/topology regressions.
- **Study note:** Same mask as die/core-siblings indicates flattened single-socket representation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/topology/package_cpus_list`
- **Purpose:** List form of package CPU membership.
- **Important value:** `0,2,4,...,46`.
- **Dependencies:** Equivalent to `package_cpus`.
- **Integration role:** Provides redundancy for parser consistency across sysfs formats.
- **Risks:** Any mismatch versus bitmap undermines fixture reliability.
- **Study note:** Even-only CPU listing is a recurring topology characteristic in this test data.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/topology/physical_package_id`
- **Purpose:** Socket/package numeric ID for `cpu10`.
- **Important value:** `0`.
- **Dependencies:** Used with `package_cpus*` for package grouping.
- **Integration role:** Enables deterministic package labeling in generated host capabilities.
- **Risks:** Wrong ID would mis-assign CPUs across packages in parsed topology.
- **Study note:** Single package assumption is explicit.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/topology/thread_siblings`
- **Purpose:** Thread sibling bitmap for `cpu10` (SMT relationship).
- **Important value:** `0004,00000400` (CPUs `10` and `34`).
- **Dependencies:** Must match `thread_siblings_list`; expected to align with `core_cpus*`.
- **Integration role:** Critical for threads-per-core inference in capability translation tests.
- **Risks:** If thread sibling data is wrong, vCPU pinning/topology logic could be validated against bad assumptions.
- **Study note:** Exact equality with `core_cpus` indicates core == SMT sibling set in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/topology/thread_siblings_list`
- **Purpose:** List representation of thread siblings.
- **Important value:** `10,34`.
- **Dependencies:** Equivalent to `thread_siblings`.
- **Integration role:** Confirms list parsing path for SMT sibling topology.
- **Risks:** Inconsistency with bitmap or core files would create contradictory SMT modeling.
- **Study note:** Final cross-check point for the two-thread sibling invariant of `cpu10`.

