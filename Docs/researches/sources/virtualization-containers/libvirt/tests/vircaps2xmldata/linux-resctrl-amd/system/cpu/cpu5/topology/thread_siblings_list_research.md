# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/topology/thread_siblings_list

Source group: `group-030373-71524c9bc527`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/topology/cluster_cpus`
- **Purpose:** Sysfs fixture for CPU5’s cluster membership as a cpumask.
- **Important value:** `00000020,00000020` sets bits for CPUs `5` and `37` (paired SMT threads).
- **Dependencies:** Must match `cluster_cpus_list`, and should align with `thread_siblings` for this AMD fixture.
- **Integration role:** Parsed by libvirt capability/topology test logic when converting host caps to XML.
- **Risks:** Mask/list mismatch or endian/bit-order parsing bugs can produce wrong topology in generated XML.
- **Study note:** In these masks, comma-separated 32-bit chunks represent higher CPU indexes across words.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/topology/cluster_cpus_list`
- **Purpose:** Human-readable cluster membership list for CPU5.
- **Important value:** `5,37` confirms two logical CPUs in the cluster set.
- **Dependencies:** Must be equivalent to `cluster_cpus` bitmask.
- **Integration role:** Cross-check/alternate parse path in topology readers.
- **Risks:** Divergence from mask file can hide parser issues or create false test failures.
- **Study note:** This fixture indicates cluster granularity effectively equals SMT-pair granularity here.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/topology/cluster_id`
- **Purpose:** Cluster ID for CPU5.
- **Important value:** `65535` (`0xFFFF`) commonly indicates “no valid cluster ID”/unsupported cluster topology.
- **Dependencies:** Interpreted alongside cluster sibling files.
- **Integration role:** Ensures libvirt handles sentinel cluster IDs correctly.
- **Risks:** Treating sentinel as real ID could create bogus cluster grouping.
- **Study note:** Useful edge case for architectures where kernel exposes file but not meaningful IDs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/topology/core_cpus`
- **Purpose:** Core-level cpumask for CPU5.
- **Important value:** `00000020,00000020` -> CPUs `5` and `37`.
- **Dependencies:** Must match `core_cpus_list`, `thread_siblings`, and expected SMT layout.
- **Integration role:** Validates mapping of logical CPUs to one physical core.
- **Risks:** Incorrect core masks break vCPU pinning and topology exposure.
- **Study note:** Here, `core_cpus` and `thread_siblings` are equivalent, as expected for SMT siblings.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/topology/core_cpus_list`
- **Purpose:** List form of CPU5’s core membership.
- **Important value:** `5,37`.
- **Dependencies:** Consistency with `core_cpus`.
- **Integration role:** Supports parsers preferring list notation.
- **Risks:** Inconsistency can make tests flaky across parser implementations.
- **Study note:** Confirms 2-way SMT for this core.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/topology/core_id`
- **Purpose:** Physical core ID associated with CPU5.
- **Important value:** `17`.
- **Dependencies:** Should be shared by all CPUs in `core_cpus_list`.
- **Integration role:** Used to build host CPU topology hierarchy in capability XML.
- **Risks:** Wrong core ID can distort socket/core/thread reporting.
- **Study note:** With CPUs `5` and `37` sharing core ID `17`, numbering is non-linear across logical CPU IDs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/topology/core_siblings`
- **Purpose:** Socket/package sibling cpumask (often all cores in package).
- **Important value:** `0000ffff,0000ffff` -> CPUs `0-15,32-47`.
- **Dependencies:** Must match `core_siblings_list` and package-level files.
- **Integration role:** Defines CPU5’s broader scheduling/topology domain within package.
- **Risks:** Misread masks may collapse or split NUMA/socket topology incorrectly.
- **Study note:** Indicates package has 32 logical CPUs in this fixture segment.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/topology/core_siblings_list`
- **Purpose:** List representation of core siblings.
- **Important value:** `0-15,32-47`.
- **Dependencies:** Equivalent to `core_siblings`.
- **Integration role:** Readable validation target for topology parser outputs.
- **Risks:** Range parsing bugs (`a-b,c-d`) are a common failure class.
- **Study note:** Gap `16-31` suggests those logical CPUs belong to other package/NUMA scope in this synthetic dataset.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/topology/die_cpus`
- **Purpose:** Die-level cpumask containing CPU5.
- **Important value:** `000000f0,000000f0` -> CPUs `4-7,36-39`.
- **Dependencies:** Must match `die_cpus_list` and `die_id`.
- **Integration role:** Tests die-aware topology extraction.
- **Risks:** Die boundary mistakes affect cache and locality modeling.
- **Study note:** CPU5 belongs to a die-sized subset larger than core pair but smaller than package.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/topology/die_cpus_list`
- **Purpose:** Human-readable die membership for CPU5.
- **Important value:** `4-7,36-39`.
- **Dependencies:** Should decode to same set as `die_cpus`.
- **Integration role:** Used in tests validating list parsing and die grouping.
- **Risks:** Off-by-one in range handling would be easy to miss without this pairwise fixture.
- **Study note:** Shows 8 logical CPUs in the die group (likely 4 cores x 2 SMT threads).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/topology/die_id`
- **Purpose:** Numeric die identifier for CPU5.
- **Important value:** `2`.
- **Dependencies:** Should be common across all CPUs in `die_cpus_list`.
- **Integration role:** Enables hierarchical package->die->core->thread modeling.
- **Risks:** Incorrect ID remaps CPUs across dies, impacting topology-sensitive scheduling.
- **Study note:** Helpful check that die IDs are independent of core IDs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/topology/package_cpus`
- **Purpose:** Package/socket cpumask for CPU5.
- **Important value:** `0000ffff,0000ffff` -> CPUs `0-15,32-47`.
- **Dependencies:** Must match `package_cpus_list`; often aligns with `core_siblings`.
- **Integration role:** Socket boundary input for libvirt host capabilities.
- **Risks:** Package mask errors can break guest topology exposure and pinning assumptions.
- **Study note:** In this fixture, package scope equals core_siblings scope.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/topology/package_cpus_list`
- **Purpose:** List form of package membership.
- **Important value:** `0-15,32-47`.
- **Dependencies:** Equivalent to `package_cpus`.
- **Integration role:** Confirms list parser consistency for socket-level sets.
- **Risks:** If list and mask drift, tests may validate the wrong parser path.
- **Study note:** Good anchor for reconstructing total logical CPUs per package in this dataset.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/topology/physical_package_id`
- **Purpose:** Socket/package numeric ID for CPU5.
- **Important value:** `0`.
- **Dependencies:** Should match all CPUs in `package_cpus_list`.
- **Integration role:** Drives package index in generated capabilities XML.
- **Risks:** Wrong package ID causes cross-socket misclassification.
- **Study note:** This CPU belongs to package 0 despite non-contiguous logical CPU numbering.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/topology/ppin`
- **Purpose:** Processor Persistent/Protected Identifier fixture value.
- **Important value:** `0x2b63d75919c4014`.
- **Dependencies:** Kernel/arch support varies; parser should tolerate presence/absence.
- **Integration role:** Supplemental per-CPU identity data in sysfs snapshot (not always used in final topology XML).
- **Risks:** Sensitive identifier handling; tests should avoid assuming PPIN is always readable.
- **Study note:** Presence here is mainly to emulate realistic sysfs contents for AMD test host snapshots.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/topology/thread_siblings`
- **Purpose:** SMT sibling cpumask for CPU5.
- **Important value:** `00000020,00000020` -> CPUs `5` and `37`.
- **Dependencies:** Must match `thread_siblings_list`, and typically `core_cpus`.
- **Integration role:** Critical for deriving threads-per-core in capabilities.
- **Risks:** Any parse bug here directly corrupts thread topology.
- **Study note:** Confirms 2-thread SMT pairing pattern for this core.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu5/topology/thread_siblings_list`
- **Purpose:** List form of SMT sibling set.
- **Important value:** `5,37`.
- **Dependencies:** Equivalent to `thread_siblings`.
- **Integration role:** Used for readable validation and alternate parser path.
- **Risks:** If comma-list parsing differs from cpumask parsing, topology output can become inconsistent.
- **Study note:** This is the key minimal set establishing CPU5’s immediate sibling relationship.

