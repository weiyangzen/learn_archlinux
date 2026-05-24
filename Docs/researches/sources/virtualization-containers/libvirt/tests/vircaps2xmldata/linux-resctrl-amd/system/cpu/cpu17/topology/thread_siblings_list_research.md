# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/topology/thread_siblings_list

Source group: `group-030121-e1504d495942`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/topology/cluster_cpus`
- **Purpose:** Sysfs cpumask for CPUs in the same cluster as logical CPU 17.
- **Important data:** `00020000,00020000` (bits map to CPUs 17 and 49).
- **Dependencies/Integration:** Should match `cluster_cpus_list`; used by libvirt test fixture parsing Linux topology masks.
- **Risks:** Mask parsing endianness/chunk-order mistakes can mis-map CPU IDs.
- **Study notes:** This fixture suggests cluster granularity equals SMT thread pair here.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/topology/cluster_cpus_list`
- **Purpose:** Human-readable list form of `cluster_cpus`.
- **Important data:** `17,49`.
- **Dependencies/Integration:** Cross-check target for mask/list consistency in test logic.
- **Risks:** If parser trusts only one representation, mask/list divergence may go undetected.
- **Study notes:** Confirms CPU 17’s paired thread is 49.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/topology/cluster_id`
- **Purpose:** Numeric cluster identifier for CPU 17.
- **Important data:** `65535` (commonly sentinel for “no cluster id” / unsupported).
- **Dependencies/Integration:** Consumers must handle sentinel values, not assume dense cluster numbering.
- **Risks:** Treating `65535` as a real cluster can create bogus topology groups.
- **Study notes:** Important edge-case value for robust capability conversion.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/topology/core_cpus`
- **Purpose:** Cpumask of logical CPUs sharing the same core as CPU 17.
- **Important data:** `00020000,00020000` → CPUs 17 and 49.
- **Dependencies/Integration:** Expected to match `thread_siblings` in SMT2 layout.
- **Risks:** Incorrect core/thread distinction can break vCPU pinning policy generation.
- **Study notes:** In this dataset, core-level and thread-sibling sets are identical.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/topology/core_cpus_list`
- **Purpose:** List form of `core_cpus`.
- **Important data:** `17,49`.
- **Dependencies/Integration:** Used for readable verification against bitmask parser output.
- **Risks:** CPU hotplug or renumbering assumptions can invalidate static fixtures.
- **Study notes:** Reinforces SMT pair mapping for core id 1 in this package.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/topology/core_id`
- **Purpose:** Core index for CPU 17 within package topology.
- **Important data:** `1`.
- **Dependencies/Integration:** Must align with grouping implied by `core_cpus(_list)`.
- **Risks:** Core IDs are not globally unique across sockets/dies.
- **Study notes:** Useful join key only when combined with package/die context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/topology/core_siblings`
- **Purpose:** Cpumask of CPUs sharing package-level core-sibling domain with CPU 17.
- **Important data:** `ffff0000,ffff0000` → CPUs 16–31 and 48–63.
- **Dependencies/Integration:** Should match `package_cpus` for this host layout.
- **Risks:** Misreading as “same core” instead of package sibling domain is a common bug.
- **Study notes:** Indicates CPU 17 belongs to a 32-logical-CPU socket slice.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/topology/core_siblings_list`
- **Purpose:** List form of `core_siblings`.
- **Important data:** `16-31,48-63`.
- **Dependencies/Integration:** Readable canonicalization target for mask conversion.
- **Risks:** Range parser bugs (split/merge boundaries) can alter socket topology.
- **Study notes:** Matches package scope exactly in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/topology/die_cpus`
- **Purpose:** Cpumask of CPUs on the same die as CPU 17.
- **Important data:** `000f0000,000f0000` → CPUs 16–19 and 48–51.
- **Dependencies/Integration:** Must align with `die_id` and `die_cpus_list`.
- **Risks:** Die boundaries are topology-critical for NUMA/cache-aware placement.
- **Study notes:** Shows a 4-core (8-thread) die segment inside package 1.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/topology/die_cpus_list`
- **Purpose:** List form of same-die CPU set.
- **Important data:** `16-19,48-51`.
- **Dependencies/Integration:** Used to validate die cpumask decode.
- **Risks:** Off-by-one in range handling would corrupt die membership.
- **Study notes:** Consistent with SMT offset of +32 between thread siblings.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/topology/die_id`
- **Purpose:** Die identifier for CPU 17.
- **Important data:** `4`.
- **Dependencies/Integration:** Scoped identifier; interpretation depends on package context.
- **Risks:** Assuming sequential die IDs across all packages may be wrong.
- **Study notes:** Must be correlated with `physical_package_id=1`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/topology/package_cpus`
- **Purpose:** Cpumask of CPUs in the same physical package/socket as CPU 17.
- **Important data:** `ffff0000,ffff0000` → CPUs 16–31 and 48–63.
- **Dependencies/Integration:** Should match `core_siblings` in this kernel topology export.
- **Risks:** Package mask errors directly affect socket-level scheduling decisions.
- **Study notes:** Socket appears to contain 16 cores / 32 threads in this numbering subset.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/topology/package_cpus_list`
- **Purpose:** List form of package cpumask.
- **Important data:** `16-31,48-63`.
- **Dependencies/Integration:** Human-readable equivalence check for package set.
- **Risks:** Inconsistent list vs mask could hide parser regressions.
- **Study notes:** Mirrors `core_siblings_list`, confirming same exported domain.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/topology/physical_package_id`
- **Purpose:** Socket/package numeric ID for CPU 17.
- **Important data:** `1`.
- **Dependencies/Integration:** Combined with core/die IDs to build globally meaningful topology keys.
- **Risks:** Treating package IDs as contiguous or stable across boots is unsafe.
- **Study notes:** Confirms CPU 17 is in second package (0-based host convention likely).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/topology/ppin`
- **Purpose:** Protected Processor Inventory Number associated with this processor/package context.
- **Important data:** `0x2b63d75919c401b`.
- **Dependencies/Integration:** Optional hardware identity signal; not always exposed on all systems.
- **Risks:** PPIN availability/privacy policies vary; consumers must handle missing/filtered values.
- **Study notes:** Fixture includes PPIN to exercise parsing of hex hardware identifiers.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/topology/thread_siblings`
- **Purpose:** Cpumask of SMT thread siblings for CPU 17.
- **Important data:** `00020000,00020000` → CPUs 17 and 49.
- **Dependencies/Integration:** Should align with `thread_siblings_list` and `core_cpus`.
- **Risks:** Misinterpreting sibling sets can overcommit shared-core resources.
- **Study notes:** Canonical SMT2 pair representation in mask form.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu17/topology/thread_siblings_list`
- **Purpose:** List form of thread-sibling cpuset.
- **Important data:** `17,49`.
- **Dependencies/Integration:** Readable parity check for thread sibling mask decoding.
- **Risks:** If list parsing differs from mask parsing, SMT topology in capabilities can drift.
- **Study notes:** Confirms two-way SMT for this logical CPU.

