# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu56/topology/thread_siblings_list

Source group: `group-031556-a2e13fa52ad8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu56/topology/core_id`

- **Purpose:** Test fixture value mirroring Linux sysfs `core_id` for logical CPU `56`.
- **Important symbol/config:** `176` (core identifier as seen by kernel topology export).
- **Dependencies:** Consumed by libvirt host CPU topology parsing tests (`virhostcpudata` dataset readers).
- **Integration role:** Combined with package/thread/sibling files to reconstruct socket/core/thread mapping.
- **Risks:** If this ID is inconsistent with sibling lists or nearby CPU fixtures, topology validation may fail or mask parser bugs.
- **Study notes:** `core_id` is not required to be globally sequential; treat as opaque ID scoped by platform behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu56/topology/core_siblings_list`

- **Purpose:** Fixture for sysfs core-level sharing mask/list for CPU `56`.
- **Important symbol/config:** `40,48,56,72` (logical CPUs in the same core-sibling domain, typically package-level sharing group in Linux naming).
- **Dependencies:** Parsed with other topology lists by test code validating sibling discovery and bitmap/list decoding.
- **Integration role:** Cross-check anchor for whether CPU `56` is grouped correctly with peer CPUs in this synthetic/recorded host layout.
- **Risks:** Misaligned lists across CPUs can create false negatives/positives in tests of NUMA/socket/core relationship logic.
- **Study notes:** Confirm reciprocal consistency: CPUs listed here should usually include `56` in their own corresponding sibling lists.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu56/topology/physical_package_id`

- **Purpose:** Fixture for socket/package assignment of CPU `56`.
- **Important symbol/config:** `1` (physical package/socket ID).
- **Dependencies:** Used alongside `core_id` and sibling data to compute hierarchical topology.
- **Integration role:** Distinguishes socket membership in multi-package test scenarios (`linux-subcores2`).
- **Risks:** Wrong package ID can distort expected topology tree and break scheduler/pinning-related test expectations.
- **Study notes:** Package IDs are kernel-reported numeric labels, not guaranteed to be dense or ordered across systems.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu56/topology/thread_siblings_list`

- **Purpose:** Fixture for SMT thread siblings of CPU `56`.
- **Important symbol/config:** `56` (singleton list indicates no sibling hyperthread exposed for this logical CPU in fixture).
- **Dependencies:** Parsed by topology code handling thread-level sibling sets and SMT detection.
- **Integration role:** Signals thread topology edge case (single-thread core view) within broader sibling/package dataset.
- **Risks:** If other files imply SMT pairing but this remains singleton, tests may reveal or accidentally hide mismatch-handling bugs.
- **Study notes:** Singleton `thread_siblings_list` is useful to validate behavior on non-SMT or partially disabled SMT configurations.

