# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/topology/thread_siblings_list

Source group: `group-030750-80aba2b1ed56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/topology/cluster_cpus`
- **Purpose:** Fixture value for Linux sysfs `cluster_cpus` mask for logical CPU 37.
- **Important data/symbols:** `0020,00002000` is a cpumask with two set bits, matching CPUs 13 and 37.
- **Dependencies:** Must stay consistent with `cluster_cpus_list`, `core_cpus`, and `thread_siblings` in this fixture.
- **Integration role:** Consumed by libvirt capability/topology parsing tests (`vircaps2xml` data path).
- **Risks:** Mask/list mismatch would cause subtle parser or expected-XML failures.
- **Study notes:** Comma-separated hex groups represent wide CPU bitmaps (higher 32-bit chunk first).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list for the same cluster mask.
- **Important data/symbols:** `13,37` indicates cluster peers for CPU 37.
- **Dependencies:** Must map exactly to `cluster_cpus` bitmask.
- **Integration role:** Validates list-format parsing alongside mask-format parsing.
- **Risks:** Divergence from mask format weakens test reliability.
- **Study notes:** This fixture models a 2-thread sibling grouping at cluster/core/thread levels.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/topology/cluster_id`
- **Purpose:** Numeric cluster identifier for CPU 37.
- **Important data/symbols:** `144`.
- **Dependencies:** Related to cluster membership files, though ID itself is an opaque kernel-provided value.
- **Integration role:** Ensures libvirt handles nontrivial cluster IDs.
- **Risks:** Treating ID as sequential/compact in code would be incorrect.
- **Study notes:** IDs should be handled as labels, not topology-derived math inputs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/topology/core_cpus`
- **Purpose:** Core-level cpumask for CPU 37.
- **Important data/symbols:** `0020,00002000` (same two CPUs: 13 and 37).
- **Dependencies:** Must align with `core_cpus_list`, and here also matches cluster/thread sibling data.
- **Integration role:** Exercises core topology extraction.
- **Risks:** If parser assumes core mask differs from thread siblings, this fixture tests that assumption.
- **Study notes:** Indicates SMT pair spans logical IDs 13 and 37.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/topology/core_cpus_list`
- **Purpose:** List form of core siblings.
- **Important data/symbols:** `13,37`.
- **Dependencies:** Must match `core_cpus`.
- **Integration role:** Cross-check path for cpulist parsing.
- **Risks:** Parser precedence bugs (mask vs list) can be caught if values disagree; here they intentionally agree.
- **Study notes:** Same pairing appears repeatedly across cluster/core/thread files.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/topology/core_id`
- **Purpose:** Core identifier for CPU 37.
- **Important data/symbols:** `8`.
- **Dependencies:** Correlates with `core_cpus*` grouping.
- **Integration role:** Used when generating per-core topology in capabilities XML.
- **Risks:** Misinterpreting core ID as global unique across sockets/dies could be wrong in general.
- **Study notes:** Core ID space is typically local to package/die context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/topology/core_siblings`
- **Purpose:** Package-level sibling mask (`core_siblings` in Linux topology naming).
- **Important data/symbols:** `aaaa,aaaaaaaa` bit pattern.
- **Dependencies:** Must match `core_siblings_list`; also consistent with die/package cpu sets in this fixture.
- **Integration role:** Tests large cpumask parsing (many CPUs set).
- **Risks:** Hex mask endianness/bit-order bugs are common here.
- **Study notes:** Pattern corresponds to odd-numbered CPUs set across the represented range.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/topology/core_siblings_list`
- **Purpose:** List form for `core_siblings`.
- **Important data/symbols:** `1,3,5,...,47` (all odd CPUs up to 47).
- **Dependencies:** Exact expansion of `aaaa,aaaaaaaa`.
- **Integration role:** Validates cpulist generation/parsing for wide masks.
- **Risks:** Off-by-one in list expansion would break topology expectations.
- **Study notes:** Suggests fixture models a 48-CPU logical space where this package/die includes odd IDs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/topology/die_cpus`
- **Purpose:** Die membership mask for CPU 37.
- **Important data/symbols:** `aaaa,aaaaaaaa`.
- **Dependencies:** Must align with `die_cpus_list`; equals core_siblings/package_cpus here.
- **Integration role:** Confirms die-level parsing path.
- **Risks:** If code assumes die granularity differs from package in all cases, this fixture challenges that.
- **Study notes:** In this dataset, die and package coverage are identical for CPU 37.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/topology/die_cpus_list`
- **Purpose:** List representation of die CPUs.
- **Important data/symbols:** `1,3,5,...,47`.
- **Dependencies:** Must match `die_cpus`.
- **Integration role:** Supports list-format branch of die topology parsing.
- **Risks:** Inconsistent list/mask handling could hide parser defects.
- **Study notes:** Same odd-CPU set reused across die/package/core_siblings scope.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/topology/die_id`
- **Purpose:** Die identifier for CPU 37.
- **Important data/symbols:** `1`.
- **Dependencies:** Interpreted with `physical_package_id` and die cpu membership.
- **Integration role:** Feeds die-tagging in generated capability topology.
- **Risks:** Assuming die IDs start at 0 everywhere may break portability.
- **Study notes:** Keep ID semantics opaque; rely on kernel-provided values.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/topology/package_cpus`
- **Purpose:** Physical package CPU mask for CPU 37.
- **Important data/symbols:** `aaaa,aaaaaaaa`.
- **Dependencies:** Must match `package_cpus_list` and be coherent with `physical_package_id`.
- **Integration role:** Socket/package topology input in the fixture.
- **Risks:** Package mask parse failures can misreport NUMA/socket layout upstream.
- **Study notes:** Mirrors die/core_siblings mask in this specific hardware snapshot.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/topology/package_cpus_list`
- **Purpose:** List form for package CPU membership.
- **Important data/symbols:** `1,3,5,...,47`.
- **Dependencies:** Exact match expected with `package_cpus`.
- **Integration role:** Validates package cpulist parser behavior.
- **Risks:** Large list parsing and ordering assumptions.
- **Study notes:** Ordered ascending list; useful as oracle for mask decoding tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/topology/physical_package_id`
- **Purpose:** Socket/package ID containing CPU 37.
- **Important data/symbols:** `1`.
- **Dependencies:** Interacts with package mask/list files.
- **Integration role:** Used to group CPUs by physical package in capabilities output.
- **Risks:** Code that conflates package ID with NUMA node ID could misbehave.
- **Study notes:** Treat as topology label only.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/topology/thread_siblings`
- **Purpose:** SMT thread sibling mask for CPU 37.
- **Important data/symbols:** `0020,00002000`.
- **Dependencies:** Must match `thread_siblings_list`; here equal to core/cluster pair.
- **Integration role:** Exercises hyperthread sibling parsing.
- **Risks:** Mis-decoding mask width can drop high-order CPU 37 bit.
- **Study notes:** Clear 2-thread SMT pairing across distant logical IDs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu37/topology/thread_siblings_list`
- **Purpose:** List form of SMT sibling set.
- **Important data/symbols:** `13,37`.
- **Dependencies:** Must align with `thread_siblings` mask.
- **Integration role:** Verifies list-based sibling parsing path.
- **Risks:** Any discrepancy with mask file undermines fixture determinism.
- **Study notes:** Confirms CPU 37’s sibling thread is CPU 13 in this captured topology.

