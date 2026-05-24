# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/topology/thread_siblings_list

Source group: `group-030093-a4090e0c201b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/topology/cluster_cpus`
- **Purpose:** Hex cpumask for CPUs in the same `cluster` as logical CPU 13 from Linux topology sysfs.
- **Important symbol/config:** `00002000,00002000` sets bits for CPUs 13 and 45 (matching the list file).
- **Dependencies:** Kernel topology export format and libvirt test parser for mask-style CPU sets.
- **Integration role:** Input fixture for `vircaps2xml` capability/topology normalization.
- **Risks/study notes:** `cluster_id=65535` suggests cluster is effectively unsupported/unknown on this platform; parser must tolerate that without dropping mask data.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list for same-cluster membership.
- **Important symbol/config:** `13,45` indicates SMT pair membership for CPU 13.
- **Dependencies:** Must be consistent with `cluster_cpus` bitmask.
- **Integration role:** Cross-check path for parsers that prefer list format over mask format.
- **Risks/study notes:** Any mask/list mismatch would expose parser precedence bugs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/topology/cluster_id`
- **Purpose:** Numeric cluster identifier for CPU 13.
- **Important symbol/config:** `65535` (`0xFFFF`) is commonly a sentinel for “no valid cluster id”.
- **Dependencies:** Kernel’s topology ID semantics.
- **Integration role:** Ensures libvirt handles absent/invalid cluster IDs in synthetic capability XML.
- **Risks/study notes:** Sentinel interpretation is architecture/kernel-version sensitive; avoid assuming real cluster topology.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/topology/core_cpus`
- **Purpose:** Hex cpumask for CPUs in the same core as CPU 13.
- **Important symbol/config:** `00002000,00002000` => CPUs 13 and 45 share core.
- **Dependencies:** SMT topology export.
- **Integration role:** Validates core-level grouping in capability generation.
- **Risks/study notes:** Confirms this fixture models 2-way SMT for the core.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/topology/core_cpus_list`
- **Purpose:** List-form representation of `core_cpus`.
- **Important symbol/config:** `13,45`.
- **Dependencies:** Consistency with `core_cpus`.
- **Integration role:** Parser equivalence test between list and mask inputs.
- **Risks/study notes:** Useful for catching off-by-one or endian mistakes in mask decoding.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/topology/core_id`
- **Purpose:** Core ID index for CPU 13.
- **Important symbol/config:** `9` identifies logical placement within package topology.
- **Dependencies:** Kernel-generated CPU/core numbering scheme.
- **Integration role:** Drives core identity in emitted host capabilities.
- **Risks/study notes:** Core IDs are not guaranteed contiguous across all systems; tests should not assume global ordering beyond fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/topology/core_siblings`
- **Purpose:** Mask of CPUs in the same package-level sibling domain as CPU 13 (here effectively package scope).
- **Important symbol/config:** `0000ffff,0000ffff` => CPUs 0-15 and 32-47.
- **Dependencies:** Kernel sibling-domain export.
- **Integration role:** Used to validate socket/package containment calculations.
- **Risks/study notes:** Naming can be confusing (`core_siblings` vs `thread_siblings`); parser must map each sysfs key correctly.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/topology/core_siblings_list`
- **Purpose:** List-form sibling domain for `core_siblings`.
- **Important symbol/config:** `0-15,32-47`.
- **Dependencies:** Must match `core_siblings` mask.
- **Integration role:** Alternate-format verification in tests.
- **Risks/study notes:** Shows sparse logical numbering (gap 16-31), important for robust CPU-set parsing.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/topology/die_cpus`
- **Purpose:** Mask of CPUs sharing die with CPU 13.
- **Important symbol/config:** `0000f000,0000f000` => CPUs 12-15 and 44-47.
- **Dependencies:** Die topology support in kernel/sysfs.
- **Integration role:** Ensures die-level granularity is preserved in capabilities.
- **Risks/study notes:** Die awareness is platform-dependent; code must handle missing die files in other fixtures.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/topology/die_cpus_list`
- **Purpose:** List-form of same-die CPU membership.
- **Important symbol/config:** `12-15,44-47`.
- **Dependencies:** Consistency with `die_cpus`.
- **Integration role:** Confirms parser behavior for ranged lists.
- **Risks/study notes:** Range parsing must preserve disjoint groups across high CPU IDs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/topology/die_id`
- **Purpose:** Die ID for CPU 13.
- **Important symbol/config:** `1`.
- **Dependencies:** Kernel die enumeration within physical package.
- **Integration role:** Contributes to hierarchical topology node identity in generated XML.
- **Risks/study notes:** Die IDs may repeat across packages; must be interpreted with package context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/topology/package_cpus`
- **Purpose:** Mask of CPUs in same physical package as CPU 13.
- **Important symbol/config:** `0000ffff,0000ffff`.
- **Dependencies:** Socket/package topology export.
- **Integration role:** Core package boundary input for capability synthesis.
- **Risks/study notes:** Should align with `physical_package_id=0`; mismatch would indicate fixture corruption.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/topology/package_cpus_list`
- **Purpose:** List-form package CPU set.
- **Important symbol/config:** `0-15,32-47`.
- **Dependencies:** Consistent with `package_cpus`.
- **Integration role:** Verifies list parser for package scope.
- **Risks/study notes:** Non-contiguous package numbering is realistic on some NUMA/firmware layouts.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/topology/physical_package_id`
- **Purpose:** Socket/package identifier for CPU 13.
- **Important symbol/config:** `0`.
- **Dependencies:** Kernel physical package mapping.
- **Integration role:** Binds CPU/die/core data to socket 0 in expected XML output.
- **Risks/study notes:** Multi-socket fixtures rely on this field for differentiation; wrong value skews topology tree.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/topology/ppin`
- **Purpose:** Protected Processor Inventory Number for package identification.
- **Important symbol/config:** `0x2b63d75919c4014` (hardware-unique token).
- **Dependencies:** CPU feature/kernel exposure of `ppin`.
- **Integration role:** Optional hardware identity datum available to capability consumers.
- **Risks/study notes:** Sensitive-ish hardware fingerprint; in real systems may require permission and may be absent.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/topology/thread_siblings`
- **Purpose:** Mask of SMT thread siblings for CPU 13.
- **Important symbol/config:** `00002000,00002000` => CPUs 13 and 45.
- **Dependencies:** SMT/thread topology export.
- **Integration role:** Confirms thread-level pairing in capability conversion.
- **Risks/study notes:** Critical for guest pinning and scheduler assumptions derived from host topology.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu13/topology/thread_siblings_list`
- **Purpose:** List-form SMT sibling set for CPU 13.
- **Important symbol/config:** `13,45`.
- **Dependencies:** Must match `thread_siblings` mask and `core_cpus` in this fixture.
- **Integration role:** Redundant representation used to ensure stable parsing across sysfs formats.
- **Risks/study notes:** Equality with `core_cpus_list` reflects one-thread-pair-per-core model in this dataset.

