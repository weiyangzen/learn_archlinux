# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu30/topology/thread_siblings_list

Source group: `group-030701-02765a1d1242`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `.../cpu30/topology/cluster_cpus`
- **Purpose:** Hex CPU mask for CPUs in the same cluster as logical CPU 30.
- **Important symbols/config:** `0000,40000040` (bitmap form).
- **Dependencies:** Must match `cluster_cpus_list`.
- **Integration role:** Input fixture for libvirt topology parsing in `vircaps2xmldata` tests.
- **Risks:** Bitmap parsing is format-sensitive (comma-separated 32-bit chunks, endianness assumptions).
- **Study notes:** Appears to encode CPUs `6` and `30`, matching sibling/thread pairing.

### FILE: `.../cpu30/topology/cluster_cpus_list`
- **Purpose:** List-form cluster membership for CPU 30.
- **Important symbols/config:** `6,30`.
- **Dependencies:** Should be equivalent to `cluster_cpus`.
- **Integration role:** Validates list parser path vs bitmap parser path.
- **Risks:** Drift between list and mask versions can cause false test failures.
- **Study notes:** Minimal 2-CPU cluster representation here.

### FILE: `.../cpu30/topology/cluster_id`
- **Purpose:** Numeric cluster identifier for CPU 30.
- **Important symbols/config:** `20`.
- **Dependencies:** Interpreted alongside `cluster_cpus*`.
- **Integration role:** Helps libvirt build hierarchy beyond core/package.
- **Risks:** If kernel/test assumptions differ on cluster support, capability output may diverge.
- **Study notes:** Distinct from `core_id` (`10`), indicating additional topology layer.

### FILE: `.../cpu30/topology/core_cpus`
- **Purpose:** Hex mask of CPUs in same core as CPU 30.
- **Important symbols/config:** `0000,40000040`.
- **Dependencies:** Must match `core_cpus_list` and `thread_siblings*`.
- **Integration role:** Provides SMT pairing data for core-level topology.
- **Risks:** Inconsistency across core/thread files can break parser invariants.
- **Study notes:** Same mask as cluster/thread siblings in this fixture.

### FILE: `.../cpu30/topology/core_cpus_list`
- **Purpose:** List-form same-core membership.
- **Important symbols/config:** `6,30`.
- **Dependencies:** Equivalent to `core_cpus`.
- **Integration role:** Cross-check path for cpulist normalization.
- **Risks:** Ordering/format normalization differences may affect strict comparisons.
- **Study notes:** Indicates 2 threads per core in this synthetic layout.

### FILE: `.../cpu30/topology/core_id`
- **Purpose:** Core index for CPU 30.
- **Important symbols/config:** `10`.
- **Dependencies:** Used with package/die IDs to form full CPU topology.
- **Integration role:** Contributes to core enumeration in generated capabilities XML.
- **Risks:** Core ID interpretation can vary if numbering is sparse/non-sequential.
- **Study notes:** Core 10 contains CPUs 6 and 30 in this dataset.

### FILE: `.../cpu30/topology/core_siblings`
- **Purpose:** Mask of all CPUs sharing the same package/socket as CPU 30 (kernel “core siblings” semantics).
- **Important symbols/config:** `5555,55555555`.
- **Dependencies:** Must align with `core_siblings_list`, `package_cpus*`, `die_cpus*`.
- **Integration role:** Encodes higher-level affinity domain used by topology logic.
- **Risks:** Easy to misread as “same core” due to filename; semantics are broader.
- **Study notes:** Pattern corresponds to even CPUs `0..46`.

### FILE: `.../cpu30/topology/core_siblings_list`
- **Purpose:** List-form of package-level sibling set.
- **Important symbols/config:** `0,2,4,...,46`.
- **Dependencies:** Equivalent to `core_siblings` mask.
- **Integration role:** Verifies parser behavior for long cpulists/ranges expansion.
- **Risks:** Long explicit lists are brittle if fixture edits are partial.
- **Study notes:** Single socket subset with 24 logical CPUs (all even IDs).

### FILE: `.../cpu30/topology/die_cpus`
- **Purpose:** Mask of CPUs in the same die as CPU 30.
- **Important symbols/config:** `5555,55555555`.
- **Dependencies:** Must match `die_cpus_list` and be coherent with `die_id`.
- **Integration role:** Exercises die-level topology support in capability generation.
- **Risks:** On systems without die info, behavior differs; fixture assumes presence.
- **Study notes:** Here die scope equals package/core-siblings scope.

### FILE: `.../cpu30/topology/die_cpus_list`
- **Purpose:** List-form die membership.
- **Important symbols/config:** `0,2,4,...,46`.
- **Dependencies:** Equivalent to `die_cpus`.
- **Integration role:** Secondary representation for parser consistency checks.
- **Risks:** Representation mismatch can hide/introduce parser regressions.
- **Study notes:** Confirms one die containing all even-numbered CPUs in this socket.

### FILE: `.../cpu30/topology/die_id`
- **Purpose:** Die identifier for CPU 30.
- **Important symbols/config:** `0`.
- **Dependencies:** Interpreted with `die_cpus*`.
- **Integration role:** Enables die grouping in produced capabilities.
- **Risks:** If code assumes nonzero/unique die IDs per package, edge cases arise.
- **Study notes:** Single-die package in this fixture.

### FILE: `.../cpu30/topology/package_cpus`
- **Purpose:** Mask of CPUs in the same physical package as CPU 30.
- **Important symbols/config:** `5555,55555555`.
- **Dependencies:** Should align with `package_cpus_list`, `physical_package_id`.
- **Integration role:** Core input for socket/package topology in libvirt.
- **Risks:** Package mask/list mismatch causes wrong socket counts in XML.
- **Study notes:** Same domain as die/core_siblings in this data.

### FILE: `.../cpu30/topology/package_cpus_list`
- **Purpose:** List-form package membership.
- **Important symbols/config:** `0,2,4,...,46`.
- **Dependencies:** Equivalent to `package_cpus`.
- **Integration role:** Confirms cpulist parsing for package scopes.
- **Risks:** Explicit enumeration may mask parser bugs around range compression.
- **Study notes:** One package with even CPU IDs only in this test model.

### FILE: `.../cpu30/topology/physical_package_id`
- **Purpose:** Physical socket/package ID for CPU 30.
- **Important symbols/config:** `0`.
- **Dependencies:** Used with `package_cpus*` for socket mapping.
- **Integration role:** Drives package index output in capabilities XML.
- **Risks:** If IDs are non-contiguous in real systems, assumptions may fail.
- **Study notes:** Single-socket scenario fixture.

### FILE: `.../cpu30/topology/thread_siblings`
- **Purpose:** Mask of SMT thread siblings for CPU 30.
- **Important symbols/config:** `0000,40000040`.
- **Dependencies:** Must match `thread_siblings_list` and `core_cpus*`.
- **Integration role:** Validates hyperthread/core-thread mapping in parser.
- **Risks:** Thread-sibling semantics are critical; wrong parse impacts vCPU pinning logic.
- **Study notes:** Two-thread sibling set (`6` and `30`).

### FILE: `.../cpu30/topology/thread_siblings_list`
- **Purpose:** List-form SMT sibling set.
- **Important symbols/config:** `6,30`.
- **Dependencies:** Equivalent to `thread_siblings`.
- **Integration role:** Companion fixture for list-vs-mask parser parity.
- **Risks:** Any divergence from mask form undermines test reliability.
- **Study notes:** Consistent with core/cluster pairing in this topology slice.

