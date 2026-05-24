# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/topology/thread_siblings_list

Source group: `group-030170-180a22d6fd76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/topology/cluster_cpus`
- **Purpose:** Fixture for `/sys/devices/system/cpu/cpu23/topology/cluster_cpus` (cpumask form).
- **Important value:** `00800000,00800000` marks CPUs `23` and `55` in a 64-CPU mask split into two 32-bit words.
- **Dependencies/Integration:** Must match `cluster_cpus_list`; consumed by libvirt capability/topology parsing tests.
- **Risks/Study notes:** If mask/list diverge, tests may validate impossible topology.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/topology/cluster_cpus_list`
- **Purpose:** Human-readable cpulist companion to `cluster_cpus`.
- **Important value:** `23,55` (same cluster peers for cpu23).
- **Dependencies/Integration:** Cross-checked against cpumask files in topology fixture.
- **Risks/Study notes:** Range/list formatting differences can break strict parsers.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/topology/cluster_id`
- **Purpose:** Cluster identifier for cpu23.
- **Important value:** `65535` (`0xFFFF`), commonly used as “no valid cluster id / not provided.”
- **Dependencies/Integration:** Interpreted with `cluster_*` files; affects whether libvirt reports cluster topology.
- **Risks/Study notes:** Sentinel handling is parser-sensitive; wrong interpretation can invent fake clusters.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/topology/core_cpus`
- **Purpose:** Core-level cpumask for cpu23.
- **Important value:** `00800000,00800000` => SMT sibling set `{23,55}`.
- **Dependencies/Integration:** Should align with `core_cpus_list` and `thread_siblings*`.
- **Risks/Study notes:** Inconsistent core/thread sets are a common topology-regression trigger.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/topology/core_cpus_list`
- **Purpose:** Readable core peer list.
- **Important value:** `23,55`.
- **Dependencies/Integration:** Mirrors `core_cpus` bitmask in list form.
- **Risks/Study notes:** Duplicate representation requires consistency checks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/topology/core_id`
- **Purpose:** Numeric core index containing cpu23.
- **Important value:** `19`.
- **Dependencies/Integration:** Used with package/die/thread data to build full CPU topology graph.
- **Risks/Study notes:** Core ID scope is package-local on many systems; avoid assuming global uniqueness.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/topology/core_siblings`
- **Purpose:** Socket/package-level sibling cpumask for cpu23.
- **Important value:** `ffff0000,ffff0000` => CPUs `16-31,48-63`.
- **Dependencies/Integration:** Should match `core_siblings_list` and `package_cpus*`.
- **Risks/Study notes:** Misread word order/bit order can shift CPU indices.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/topology/core_siblings_list`
- **Purpose:** List-form of `core_siblings`.
- **Important value:** `16-31,48-63`.
- **Dependencies/Integration:** Confirms cpu23 belongs to package subset, not all 0-63 CPUs.
- **Risks/Study notes:** Critical for NUMA/socket-aware scheduling logic in higher layers.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/topology/die_cpus`
- **Purpose:** Die-local cpumask for cpu23.
- **Important value:** `00f00000,00f00000` => CPUs `20-23,52-55`.
- **Dependencies/Integration:** Must align with `die_cpus_list` and `die_id`.
- **Risks/Study notes:** Die topology is newer than core/package data; parser fallback behavior matters.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/topology/die_cpus_list`
- **Purpose:** Readable die membership list.
- **Important value:** `20-23,52-55`.
- **Dependencies/Integration:** Companion to `die_cpus` bitmask.
- **Risks/Study notes:** Small-range masks are easy to validate manually during fixture review.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/topology/die_id`
- **Purpose:** Die index for cpu23.
- **Important value:** `6`.
- **Dependencies/Integration:** Joined with `physical_package_id=1` to place this die within socket 1.
- **Risks/Study notes:** Die ID numbering is platform-dependent; tests should avoid overgeneralizing.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/topology/package_cpus`
- **Purpose:** Package-wide cpumask for cpu23.
- **Important value:** `ffff0000,ffff0000` (same set as `core_siblings` here).
- **Dependencies/Integration:** Should match `package_cpus_list` and `physical_package_id`.
- **Risks/Study notes:** Equality with `core_siblings` is expected on many Linux topologies but not universal.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/topology/package_cpus_list`
- **Purpose:** List-form package membership.
- **Important value:** `16-31,48-63`.
- **Dependencies/Integration:** Cross-validates package mask representation.
- **Risks/Study notes:** Any mismatch with package mask may indicate fixture corruption.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/topology/physical_package_id`
- **Purpose:** Socket/package identifier for cpu23.
- **Important value:** `1` (cpu23 belongs to second physical package in 0-based numbering).
- **Dependencies/Integration:** Anchors package-level grouping with `package_cpus*`.
- **Risks/Study notes:** ID base (0 vs 1) assumptions can cause off-by-one interpretation errors.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/topology/ppin`
- **Purpose:** Processor package identifier value exposed by kernel.
- **Important value:** `0x2b63d75919c401b`.
- **Dependencies/Integration:** Usually optional in topology consumers; may be ignored if unavailable.
- **Risks/Study notes:** Real-looking PPIN values can be sensitive on real hosts; fixtures should avoid accidental leakage from production captures.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/topology/thread_siblings`
- **Purpose:** SMT thread sibling cpumask for cpu23.
- **Important value:** `00800000,00800000` => sibling pair `{23,55}`.
- **Dependencies/Integration:** Must match `thread_siblings_list`; usually consistent with `core_cpus*`.
- **Risks/Study notes:** Key for vCPU pinning and topology export correctness.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu23/topology/thread_siblings_list`
- **Purpose:** Readable SMT sibling list.
- **Important value:** `23,55`.
- **Dependencies/Integration:** Final consistency point with core/thread cpumasks in this fixture.
- **Risks/Study notes:** If SMT is disabled in other fixtures, this file often becomes single-CPU; keep scenario distinctions clear.

