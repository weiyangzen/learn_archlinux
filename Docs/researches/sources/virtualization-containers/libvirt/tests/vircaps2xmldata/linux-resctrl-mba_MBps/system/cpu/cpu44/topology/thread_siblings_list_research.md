# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/topology/thread_siblings_list

Source group: `group-030806-8b70b63bdc0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/topology/cluster_cpus`
- **Purpose:** Hex cpumask for CPUs in CPU44’s cluster.
- **Important symbols/config:** `1000,00100000` (kernel cpumask string format).
- **Dependencies:** Must match `cluster_cpus_list` for the same CPU.
- **Integration role:** Fixture input for libvirt capability/topology parsing tests.
- **Risks:** Cpumask segment ordering can be misread; parser bugs may appear if mask/list disagree.
- **Study notes:** Appears to represent the same 2-CPU set as thread/core siblings (`20,44`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list for CPU44’s cluster.
- **Important symbols/config:** `20,44`.
- **Dependencies:** Should be equivalent to `cluster_cpus` bitmask.
- **Integration role:** Cross-check path for list-vs-mask parsing logic.
- **Risks:** Any mismatch with bitmask creates ambiguous topology in tests.
- **Study notes:** Indicates cluster membership is a pair, not a large shared group.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/topology/cluster_id`
- **Purpose:** Numeric cluster identifier for CPU44.
- **Important symbols/config:** `10`.
- **Dependencies:** Interpreted alongside cluster CPU set files.
- **Integration role:** Validates that libvirt maps CPU44 into correct cluster object.
- **Risks:** ID semantics are platform-defined; tests must avoid over-assuming global meaning.
- **Study notes:** Distinct from `core_id=5`, so cluster numbering is independent.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/topology/core_cpus`
- **Purpose:** Hex cpumask of CPUs in CPU44’s core.
- **Important symbols/config:** `1000,00100000`.
- **Dependencies:** Must match `core_cpus_list`.
- **Integration role:** Tests core membership derivation from sysfs mask format.
- **Risks:** Mask decoding errors can miscompute sibling threads.
- **Study notes:** Same mask as cluster/thread siblings here, implying core==cluster for this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/topology/core_cpus_list`
- **Purpose:** List form of CPUs in CPU44’s core.
- **Important symbols/config:** `20,44`.
- **Dependencies:** Must align with `core_cpus` and `thread_siblings_list`.
- **Integration role:** Provides readable expected data for parser verification.
- **Risks:** Divergence from related files would invalidate topology consistency.
- **Study notes:** Suggests 2-way SMT siblings on this core.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/topology/core_id`
- **Purpose:** Core index for CPU44.
- **Important symbols/config:** `5`.
- **Dependencies:** Used with core cpuset files to group logical CPUs.
- **Integration role:** Ensures libvirt exports stable core identifiers.
- **Risks:** Core IDs are not guaranteed contiguous/portable across systems.
- **Study notes:** CPU44 belongs to logical core 5 in this synthetic topology.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/topology/core_siblings`
- **Purpose:** Cpumask of CPUs sharing higher-level package scope with CPU44.
- **Important symbols/config:** `5555,55555555`.
- **Dependencies:** Must match `core_siblings_list`.
- **Integration role:** Tests socket/package sibling mask parsing.
- **Risks:** Hex pattern parsing is easy to mishandle due to grouped mask notation.
- **Study notes:** Pattern corresponds to many even-numbered CPUs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/topology/core_siblings_list`
- **Purpose:** List of package-level siblings for CPU44.
- **Important symbols/config:** `0,2,4,...,46` (all even CPUs up to 46).
- **Dependencies:** Equivalent to `core_siblings` mask; should also align with die/package cpus lists.
- **Integration role:** Validates parser treatment of broad sibling domains.
- **Risks:** If test logic assumes consecutive CPU IDs, this sparse-even pattern can expose bugs.
- **Study notes:** Indicates a topology fixture where one sibling domain includes only even logical CPUs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/topology/die_cpus`
- **Purpose:** Cpumask of CPUs in same die as CPU44.
- **Important symbols/config:** `5555,55555555`.
- **Dependencies:** Must equal `die_cpus_list`.
- **Integration role:** Confirms die-level topology extraction.
- **Risks:** Die support differs across kernels/architectures; fixture-specific assumptions may not generalize.
- **Study notes:** Same membership as core/package siblings in this dataset.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/topology/die_cpus_list`
- **Purpose:** List form of same-die CPUs.
- **Important symbols/config:** `0,2,4,...,46`.
- **Dependencies:** Should mirror `die_cpus` mask.
- **Integration role:** Readable check for die grouping behavior.
- **Risks:** Overlap with package list may hide parser bugs that only show when die != package.
- **Study notes:** Here die scope appears identical to package scope.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/topology/die_id`
- **Purpose:** Die identifier for CPU44.
- **Important symbols/config:** `0`.
- **Dependencies:** Interpreted with die cpuset files.
- **Integration role:** Tests die ID mapping in capabilities output.
- **Risks:** Some environments omit/virtualize die IDs; parser must handle absence elsewhere.
- **Study notes:** Single-die representation in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/topology/package_cpus`
- **Purpose:** Cpumask of CPUs in same physical package/socket as CPU44.
- **Important symbols/config:** `5555,55555555`.
- **Dependencies:** Must match `package_cpus_list` and correlate with `physical_package_id`.
- **Integration role:** Verifies socket-level grouping logic.
- **Risks:** Mask/list inconsistency can cascade into wrong socket counts.
- **Study notes:** Matches die/core_siblings scope for this test case.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/topology/package_cpus_list`
- **Purpose:** List form of package CPUs.
- **Important symbols/config:** `0,2,4,...,46`.
- **Dependencies:** Should be equivalent to `package_cpus`.
- **Integration role:** Expected value for socket membership assertions.
- **Risks:** Sparse index sets can break naive range-based parsing.
- **Study notes:** Package includes only even CPU IDs in this synthetic input.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/topology/physical_package_id`
- **Purpose:** Socket/package ID for CPU44.
- **Important symbols/config:** `0`.
- **Dependencies:** Works with `package_cpus*` for package topology.
- **Integration role:** Input for libvirt `<topology>`/capability socket mapping.
- **Risks:** Assumptions of multi-socket numbering are not exercised by this single-ID fixture.
- **Study notes:** Confirms CPU44 belongs to package 0.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/topology/thread_siblings`
- **Purpose:** Cpumask of logical threads sharing CPU44’s physical core.
- **Important symbols/config:** `1000,00100000`.
- **Dependencies:** Must match `thread_siblings_list`; should align with `core_cpus`.
- **Integration role:** Tests SMT sibling recognition.
- **Risks:** Bit-order confusion in cpumask decoding can swap/lose sibling IDs.
- **Study notes:** Indicates a 2-thread sibling set.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu44/topology/thread_siblings_list`
- **Purpose:** List form of SMT thread siblings for CPU44.
- **Important symbols/config:** `20,44`.
- **Dependencies:** Equivalent to `thread_siblings` mask.
- **Integration role:** Human-readable expected SMT mapping for test comparisons.
- **Risks:** If parser normalizes/sorts incorrectly, sibling pairing may break.
- **Study notes:** CPU44’s sibling thread is CPU20; consistent with core/cluster pair data.

