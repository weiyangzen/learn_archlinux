# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/topology/thread_siblings_list

Source group: `group-030457-1b3cfbf2477e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/topology/cluster_cpus`
- **Purpose:** Fixture copy of Linux `cluster_cpus` mask for logical CPU 60.
- **Important data:** `10000000,10000000` (same mask shape as core/thread siblings for this CPU in this dataset).
- **Dependencies:** Paired with `cluster_cpus_list` for human-readable validation.
- **Integration role:** Input to libvirt `vircaps2xml` test topology parsing.
- **Risks/study notes:** Hex cpumap parsing is endian/format-sensitive; this value must stay consistent with list form (`28,60`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/topology/cluster_cpus_list`
- **Purpose:** List-form companion to `cluster_cpus`.
- **Important data:** `28,60` (CPU 60 grouped with CPU 28 at cluster scope in this fixture).
- **Dependencies:** Must match `cluster_cpus` bitmask.
- **Integration role:** Easier assertion target in tests/debug than raw bitmap.
- **Risks/study notes:** Mismatch with bitmap would indicate fixture corruption or parser bug.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/topology/cluster_id`
- **Purpose:** Cluster identifier for CPU 60.
- **Important data:** `65535` (commonly sentinel-like “no valid cluster id” value in sysfs contexts).
- **Dependencies:** Interpreted alongside cluster sibling files.
- **Integration role:** Tests how libvirt handles absent/undefined cluster topology.
- **Risks/study notes:** Sentinel handling is easy to regress if code assumes non-negative small IDs only.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/topology/core_cpus`
- **Purpose:** Core-level cpumap for CPU 60.
- **Important data:** `10000000,10000000`.
- **Dependencies:** Should equal `core_cpus_list` semantics.
- **Integration role:** Verifies parser’s core sibling mask decoding.
- **Risks/study notes:** Needs consistency with `thread_siblings` in this AMD fixture where both show `28,60`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/topology/core_cpus_list`
- **Purpose:** Human-readable core-level CPU set.
- **Important data:** `28,60`.
- **Dependencies:** Must map exactly to `core_cpus`.
- **Integration role:** Supports expected XML topology relationships for CPU/core mapping.
- **Risks/study notes:** Any edit here requires synchronized update of bitmap file and likely sibling files.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/topology/core_id`
- **Purpose:** Numeric core ID of CPU 60.
- **Important data:** `8`.
- **Dependencies:** Interpreted with `core_cpus(_list)` and package/die IDs.
- **Integration role:** Key primitive for building topology hierarchy in test output.
- **Risks/study notes:** Duplicate core IDs across packages are valid on many systems; parser must scope correctly.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/topology/core_siblings`
- **Purpose:** Package-level sibling mask (`core_siblings` sysfs naming).
- **Important data:** `ffff0000,ffff0000`.
- **Dependencies:** Must match `core_siblings_list`.
- **Integration role:** Defines broader CPU neighborhood for socket/package topology parsing.
- **Risks/study notes:** Large masks exercise parser handling of multi-word cpumaps.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/topology/core_siblings_list`
- **Purpose:** List form of `core_siblings`.
- **Important data:** `16-31,48-63`.
- **Dependencies:** Equivalent to `ffff0000,ffff0000`.
- **Integration role:** Confirms CPU 60 belongs to this full package-level sibling range.
- **Risks/study notes:** Range parsing bugs (inclusive bounds, commas) are common failure points.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/topology/die_cpus`
- **Purpose:** Die-level cpumap for CPU 60.
- **Important data:** `f0000000,f0000000`.
- **Dependencies:** Must align with `die_cpus_list`.
- **Integration role:** Supports die topology extraction used by capabilities generation.
- **Risks/study notes:** Partial-range masks validate non-contiguous block interpretation across words.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/topology/die_cpus_list`
- **Purpose:** List representation of die CPU set.
- **Important data:** `28-31,60-63`.
- **Dependencies:** Pair with `die_cpus` and `die_id`.
- **Integration role:** Constrains die membership around CPU 60 in expected topology model.
- **Risks/study notes:** Useful cross-check against package set (`16-31,48-63`) to ensure hierarchy nesting.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/topology/die_id`
- **Purpose:** Die identifier for CPU 60.
- **Important data:** `5`.
- **Dependencies:** Combined with `physical_package_id` and die cpu set.
- **Integration role:** Distinguishes multiple dies within a package in test data.
- **Risks/study notes:** Parser should not assume die IDs are dense or start at zero.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/topology/package_cpus`
- **Purpose:** Package CPU mask for CPU 60.
- **Important data:** `ffff0000,ffff0000`.
- **Dependencies:** Mirrors `package_cpus_list`; consistent with `core_siblings` in this fixture.
- **Integration role:** Input for socket/package-level capability topology.
- **Risks/study notes:** Redundant representations (`package_cpus` vs `core_siblings`) can diverge if edited manually.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/topology/package_cpus_list`
- **Purpose:** List form of package CPU set.
- **Important data:** `16-31,48-63`.
- **Dependencies:** Must match `package_cpus`.
- **Integration role:** Clarifies package membership used in generated XML assertions.
- **Risks/study notes:** Keep aligned with `physical_package_id=1`; otherwise hierarchy conflicts.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/topology/physical_package_id`
- **Purpose:** Socket/package ID for CPU 60.
- **Important data:** `1`.
- **Dependencies:** Interacts with package sibling masks/lists.
- **Integration role:** Core key for grouping CPUs into physical packages in tests.
- **Risks/study notes:** If package ID changes, sibling masks and many fixture peers likely require updates.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/topology/ppin`
- **Purpose:** Processor PPIN value captured from sysfs.
- **Important data:** `0x2b63d75919c401b`.
- **Dependencies:** Hardware/firmware-exposed value; usually opaque identifier.
- **Integration role:** Preserves realistic sysfs surface for parser robustness.
- **Risks/study notes:** Potentially sensitive/host-specific identifier; avoid reusing across privacy-sensitive contexts.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/topology/thread_siblings`
- **Purpose:** SMT thread sibling cpumap for CPU 60.
- **Important data:** `10000000,10000000`.
- **Dependencies:** Should match `thread_siblings_list`.
- **Integration role:** Validates thread-level topology parsing for hyperthread pair/group.
- **Risks/study notes:** Must remain consistent with `core_cpus` in this fixture; divergence would alter core/thread semantics.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu60/topology/thread_siblings_list`
- **Purpose:** Human-readable SMT sibling list.
- **Important data:** `28,60`.
- **Dependencies:** Equivalent to `thread_siblings` bitmap.
- **Integration role:** Directly interpretable expected relation for CPU 60’s thread group.
- **Risks/study notes:** Good anchor for quick manual sanity checks of topology fixture integrity.

