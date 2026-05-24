# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/topology/thread_siblings_list

Source group: `group-030715-a52cc1f9e625`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/topology/cluster_cpus`
- **Purpose:** Sysfs fixture for CPU32 cluster membership as a cpumask string.
- **Important symbols/config:** `0001,00000100` encodes CPUs `8` and `32` in mask form.
- **Dependencies:** Paired with `cluster_cpus_list` for human-readable equivalent.
- **Integration role:** Part of mocked `/sys/devices/system` consumed by `vircaps2xmltest` via file-wrapper prefixing.
- **Risks:** If mask and list diverge, test fixture realism drops and may hide parser/normalization regressions.
- **Study notes:** Here it matches `cluster_cpus_list` (`8,32`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/topology/cluster_cpus_list`
- **Purpose:** Cluster membership in list notation for CPU32.
- **Important symbols/config:** `8,32` indicates a 2-thread cluster domain.
- **Dependencies:** Logical counterpart to `cluster_cpus` bitmask.
- **Integration role:** Reflects Linux topology text shape used in capabilities synthesis tests.
- **Risks:** Non-canonical ordering/format changes could affect strict fixture comparisons.
- **Study notes:** Consistent with `thread_siblings_list` and `core_cpus_list` in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/topology/cluster_id`
- **Purpose:** Numeric cluster identifier for CPU32.
- **Important symbols/config:** Value `4`.
- **Dependencies:** Used conceptually with `cluster_cpus*` files.
- **Integration role:** Exercises cluster topology propagation into capability structures.
- **Risks:** Cluster ID semantics can vary by architecture/kernel behavior; fixture locks one expected shape.
- **Study notes:** Useful for validating nonzero cluster IDs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/topology/core_cpus`
- **Purpose:** Core-sharing cpumask for CPU32.
- **Important symbols/config:** `0001,00000100` => CPUs `8` and `32`.
- **Dependencies:** Mirrors `core_cpus_list`.
- **Integration role:** Represents SMT sibling set at core granularity.
- **Risks:** Duplication with thread sibling domain may be intentional but can obscure distinctions if future kernels diverge.
- **Study notes:** Equal to `thread_siblings` in this dataset.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/topology/core_cpus_list`
- **Purpose:** Core-sharing CPUs list for CPU32.
- **Important symbols/config:** `8,32`.
- **Dependencies:** Equivalent to `core_cpus` mask.
- **Integration role:** Topology fixture for parser paths expecting list form.
- **Risks:** Format assumptions (comma-separated, no spaces) are baked into fixture.
- **Study notes:** Aligned with cluster/thread sibling lists here.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/topology/core_id`
- **Purpose:** Core index containing CPU32.
- **Important symbols/config:** Value `2`.
- **Dependencies:** Typically interpreted alongside package/die/cluster identifiers.
- **Integration role:** Read by host CPU topology code and serialized into capabilities XML.
- **Risks:** ID numbering is platform-specific; tests must avoid over-generalizing absolute values.
- **Study notes:** Confirms fixture models repeated core IDs across SMT threads.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/topology/core_siblings`
- **Purpose:** Package-level sibling domain mask for CPU32.
- **Important symbols/config:** `5555,55555555` (even CPUs across a range).
- **Dependencies:** Must match `core_siblings_list`.
- **Integration role:** Emulates wider CPU locality domain used by topology consumers.
- **Risks:** Large masks are error-prone to hand-edit.
- **Study notes:** Equivalent list includes `0..46` step 2.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/topology/core_siblings_list`
- **Purpose:** List form of `core_siblings`.
- **Important symbols/config:** `0,2,4,...,46` (even CPUs only).
- **Dependencies:** Should bijectively map to `core_siblings`.
- **Integration role:** Supports validation of multi-CPU sibling domains in mocked sysfs.
- **Risks:** Long explicit lists can drift from mask if modified manually.
- **Study notes:** Matches `die_cpus_list` and `package_cpus_list` in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/topology/die_cpus`
- **Purpose:** Die membership cpumask for CPU32.
- **Important symbols/config:** `5555,55555555`.
- **Dependencies:** Paired with `die_cpus_list` and `die_id`.
- **Integration role:** Exercises die-aware topology fixture coverage.
- **Risks:** Some kernels/arches may omit or special-case die IDs; fixture is one concrete case.
- **Study notes:** Same domain as package/core siblings in this synthetic topology.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/topology/die_cpus_list`
- **Purpose:** Die membership list form.
- **Important symbols/config:** Even CPUs `0..46`.
- **Dependencies:** Mirrors `die_cpus`.
- **Integration role:** Helps ensure list-based topology reads remain stable in tests.
- **Risks:** If future code relies on distinct die/package sets, this equal-valued fixture may not expose issues.
- **Study notes:** Deliberately simple/unified topology domain.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/topology/die_id`
- **Purpose:** Die identifier for CPU32.
- **Important symbols/config:** `0`.
- **Dependencies:** Consumed with `die_cpus*`.
- **Integration role:** Supports capability generation paths that include die IDs.
- **Risks:** `0` default may mask handling differences vs absent/negative die IDs.
- **Study notes:** In libvirt, missing/negative die IDs are normalized; this fixture tests positive-present case.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/topology/package_cpus`
- **Purpose:** Physical package membership mask.
- **Important symbols/config:** `5555,55555555`.
- **Dependencies:** Paired with `package_cpus_list` and `physical_package_id`.
- **Integration role:** Models socket-level affinity domain for capabilities.
- **Risks:** Identical die/package masks may not cover multi-die-per-package edge cases.
- **Study notes:** Represents a single-package synthetic host slice.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/topology/package_cpus_list`
- **Purpose:** Package membership list notation.
- **Important symbols/config:** Even CPUs `0..46`.
- **Dependencies:** Must match `package_cpus`.
- **Integration role:** Input realism for kernel-like sysfs parsing in tests.
- **Risks:** Long explicit list maintenance burden.
- **Study notes:** Same set as `core_siblings_list`/`die_cpus_list`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/topology/physical_package_id`
- **Purpose:** Socket/package ID for CPU32.
- **Important symbols/config:** `0`.
- **Dependencies:** Interpreted with `package_cpus*`.
- **Integration role:** Read by host CPU topology code used during capabilities construction.
- **Risks:** Single-socket ID fixtures won’t catch cross-socket numbering bugs.
- **Study notes:** Confirms baseline package-aware code path.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/topology/thread_siblings`
- **Purpose:** SMT thread sibling mask for CPU32.
- **Important symbols/config:** `0001,00000100` => CPUs `8` and `32`.
- **Dependencies:** Equivalent to `thread_siblings_list`; also semantically related to `core_cpus*`.
- **Integration role:** Critical for `virHostCPUGetSiblingsList`-style parsing into capabilities CPU sibling attributes.
- **Risks:** If only list form is consumed in some paths, mask-only regressions may be missed elsewhere.
- **Study notes:** This file is Linux-typical, but libvirt code path prominently reads `thread_siblings_list`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/topology/thread_siblings_list`
- **Purpose:** SMT sibling list for CPU32.
- **Important symbols/config:** `8,32`.
- **Dependencies:** Paired with `thread_siblings`.
- **Integration role:** Directly relevant to libvirt host topology parsing used for capabilities XML output.
- **Risks:** Any mismatch with expected CPU numbering scheme can alter generated XML and break golden tests.
- **Study notes:** Compact 2-way SMT example; consistent with core/cluster sibling grouping for this CPU.

