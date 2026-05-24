# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/topology/thread_siblings_list

Source group: `group-030303-04528d94bcf3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/topology/cluster_cpus`
- **Purpose:** Hex cpumask for CPUs in the same cluster as logical CPU 40 in this fixture.
- **Important symbols/config:** `00000100,00000100` (mask form, two 32-bit groups).
- **Dependencies:** Linux sysfs topology mask format; libvirt test parser that consumes mask files.
- **Integration role:** Should align with `cluster_cpus_list`, `core_cpus`, and `thread_siblings` for consistency.
- **Risks/study notes:** Mask/list drift is a common failure mode; verify bit positions map to CPUs `8,40`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/topology/cluster_cpus_list`
- **Purpose:** List-form cluster membership for CPU 40.
- **Important symbols/config:** `8,40`.
- **Dependencies:** Kernel list encoding conventions; test conversion logic comparing list vs mask files.
- **Integration role:** Human-readable counterpart to `cluster_cpus`.
- **Risks/study notes:** Must stay equivalent to mask file; any mismatch can produce wrong capability XML.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/topology/cluster_id`
- **Purpose:** Cluster identifier for CPU 40.
- **Important symbols/config:** `65535` (often sentinel/“no cluster id” style value on some platforms).
- **Dependencies:** Kernel topology exposure policy for AMD; libvirt handling of large/sentinel IDs.
- **Integration role:** Helps determine whether cluster topology should be emitted or ignored.
- **Risks/study notes:** Sentinel semantics are platform-specific; parser should not treat this as a normal dense ID.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/topology/core_cpus`
- **Purpose:** Hex cpumask of CPUs in the same core domain as CPU 40.
- **Important symbols/config:** `00000100,00000100`.
- **Dependencies:** Same mask parser path used for sibling/core topology.
- **Integration role:** Cross-checks with `core_cpus_list`, `core_id`, and `thread_siblings`.
- **Risks/study notes:** Here it matches thread siblings, implying a 2-thread SMT pair across IDs `8` and `40`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/topology/core_cpus_list`
- **Purpose:** List-form core-domain CPUs for CPU 40.
- **Important symbols/config:** `8,40`.
- **Dependencies:** Sysfs list parsing in test data consumer.
- **Integration role:** Redundant representation used to validate topology conversion robustness.
- **Risks/study notes:** Keep synchronized with `core_cpus`; list parsing edge cases (ranges vs commas) are relevant in other files.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/topology/core_id`
- **Purpose:** Core index for logical CPU 40.
- **Important symbols/config:** `24`.
- **Dependencies:** Kernel CPU numbering/topology model.
- **Integration role:** Used to group logical CPUs into one core in capability output.
- **Risks/study notes:** Non-trivial mapping (`cpu40` -> `core_id 24`) indicates global numbering, not local-to-die numbering.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/topology/core_siblings`
- **Purpose:** Hex cpumask of CPUs sharing the package-level core-sibling domain with CPU 40.
- **Important symbols/config:** `0000ffff,0000ffff`.
- **Dependencies:** Sysfs topology mask semantics for sibling domains.
- **Integration role:** Should match package domain in this fixture (`package_cpus`).
- **Risks/study notes:** Broad domain mask tests parser handling of multi-range CPU sets.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/topology/core_siblings_list`
- **Purpose:** List-form core sibling domain.
- **Important symbols/config:** `0-15,32-47`.
- **Dependencies:** Range parsing logic.
- **Integration role:** Verifies conversion from disjoint ranges to internal CPU sets/XML.
- **Risks/study notes:** Discontiguous ranges are easy to mishandle in simplistic parsers.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/topology/die_cpus`
- **Purpose:** Hex cpumask of CPUs in same die as CPU 40.
- **Important symbols/config:** `00000f00,00000f00`.
- **Dependencies:** Die topology support in kernel sysfs and libvirt parser.
- **Integration role:** Supports die-level grouping in capabilities.
- **Risks/study notes:** Must correspond to `die_cpus_list`; wrong die mask can misrepresent NUMA/cache locality.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/topology/die_cpus_list`
- **Purpose:** List-form die membership for CPU 40.
- **Important symbols/config:** `8-11,40-43`.
- **Dependencies:** CPU range decoding.
- **Integration role:** Human-checkable equivalent of `die_cpus`.
- **Risks/study notes:** Two mirrored ranges suggest paired SMT layout across numbering halves.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/topology/die_id`
- **Purpose:** Die identifier for CPU 40.
- **Important symbols/config:** `3`.
- **Dependencies:** Kernel die ID reporting.
- **Integration role:** Key for die grouping in generated host capabilities.
- **Risks/study notes:** ID cardinality/ordering may be non-contiguous across systems; tests should not assume zero-based dense sequence globally.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/topology/package_cpus`
- **Purpose:** Hex cpumask of CPUs in same physical package as CPU 40.
- **Important symbols/config:** `0000ffff,0000ffff`.
- **Dependencies:** Package/socket topology from sysfs.
- **Integration role:** Forms socket-level CPU set in capabilities.
- **Risks/study notes:** Equals `core_siblings` here; parser should tolerate identical domains from different files.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/topology/package_cpus_list`
- **Purpose:** List-form package CPU set.
- **Important symbols/config:** `0-15,32-47`.
- **Dependencies:** Range list parsing.
- **Integration role:** Cross-validates package mask and improves fixture readability.
- **Risks/study notes:** Large ranges test boundary handling around commas/hyphens.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/topology/physical_package_id`
- **Purpose:** Socket/package numeric ID for CPU 40.
- **Important symbols/config:** `0`.
- **Dependencies:** Kernel physical package reporting.
- **Integration role:** Maps CPU groups to socket IDs in emitted XML.
- **Risks/study notes:** Multi-socket assumptions must not be hardcoded from this single-socket sample value.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/topology/ppin`
- **Purpose:** Processor Package Identifier exposure in fixture.
- **Important symbols/config:** `0x2b63d75919c4014` (hex identifier-like value).
- **Dependencies:** Platform/kernel support for `ppin`; parser tolerance for optional presence.
- **Integration role:** May be consumed for host identification/testing of sysfs completeness.
- **Risks/study notes:** Potentially sensitive real-like identifier; ensure test data policy allows static hardware-like IDs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/topology/thread_siblings`
- **Purpose:** Hex cpumask of SMT thread siblings for CPU 40.
- **Important symbols/config:** `00000100,00000100`.
- **Dependencies:** SMT topology export and mask parser.
- **Integration role:** Critical for thread/core relationship in capability generation and pinning logic.
- **Risks/study notes:** Should match `thread_siblings_list` and typically `core_cpus` on SMT systems.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu40/topology/thread_siblings_list`
- **Purpose:** List-form SMT sibling set for CPU 40.
- **Important symbols/config:** `8,40`.
- **Dependencies:** Standard sysfs list parsing.
- **Integration role:** Human-readable SMT pairing used to verify mask interpretation.
- **Risks/study notes:** This file is a high-signal sanity check for logical CPU pairing in the fixture.

