# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu52/topology/thread_siblings_list

Source group: `group-030394-3a38b2b76894`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `cluster_cpus`
- **Purpose:** Sysfs cpumask fixture for `cpu52` cluster membership in libvirt `vircaps2xmldata` test data.
- **Important value:** `00100000,00100000` (hex mask form) aligns with the paired list file showing CPUs `20,52`.
- **Dependencies:** Linux sysfs topology mask encoding conventions; parser logic that reads mask-form files.
- **Integration role:** Lets tests verify mask-to-topology parsing consistency for AMD/resctrl snapshots.
- **Risks / study notes:** Mask endianness/word-splitting assumptions are easy to misread; always cross-check with `*_list`.

### `cluster_cpus_list`
- **Purpose:** Human-readable cluster membership counterpart to `cluster_cpus`.
- **Important value:** `20,52`.
- **Dependencies:** Kernel-generated `*_list` formatting (comma/range syntax).
- **Integration role:** Ground-truth readability check for libvirt parsing and expected XML topology output.
- **Risks / study notes:** If mask and list drift, tests may pass/fail depending on which representation parser trusts.

### `cluster_id`
- **Purpose:** Cluster identifier for logical CPU 52 in topology fixture.
- **Important value:** `65535` (commonly used as “invalid/none/unsupported” sentinel).
- **Dependencies:** Kernel topology export semantics for `cluster_id`.
- **Integration role:** Exercises handling of non-standard/sentinel cluster IDs in capability conversion.
- **Risks / study notes:** Code must not treat `65535` as a normal cluster index.

### `core_cpus`
- **Purpose:** cpumask of CPUs sharing the same core as CPU 52.
- **Important value:** `00100000,00100000`, matching CPUs `20,52`.
- **Dependencies:** SMT/core topology reporting by kernel.
- **Integration role:** Confirms mapping of sibling threads within a core in test conversion path.
- **Risks / study notes:** Same value as thread siblings here; parser should still respect file semantics, not assume uniqueness.

### `core_cpus_list`
- **Purpose:** Readable list of same-core CPUs for CPU 52.
- **Important value:** `20,52`.
- **Dependencies:** Sysfs list syntax parsing.
- **Integration role:** Validates core-level grouping in expected XML capabilities.
- **Risks / study notes:** Indicates 2-way thread pairing across distant CPU IDs (likely multi-node numbering).

### `core_id`
- **Purpose:** Numeric core ID of CPU 52.
- **Important value:** `16`.
- **Dependencies:** Kernel core ID enumeration within package/node context.
- **Integration role:** Used with sibling masks/lists to build hierarchical CPU topology.
- **Risks / study notes:** `core_id` uniqueness is usually scoped, not global; consumers must combine with package/die context.

### `core_siblings`
- **Purpose:** cpumask for CPUs in the same package domain as CPU 52.
- **Important value:** `ffff0000,ffff0000`.
- **Dependencies:** Kernel package-sibling reporting and mask formatting.
- **Integration role:** Drives socket/package-level topology construction in tests.
- **Risks / study notes:** Broad mask means many CPUs share package; incorrect bit-order handling causes large topology errors.

### `core_siblings_list`
- **Purpose:** Readable package sibling set for CPU 52.
- **Important value:** `16-31,48-63`.
- **Dependencies:** Kernel range-list formatting.
- **Integration role:** Cross-check against `core_siblings` mask in parser tests.
- **Risks / study notes:** Non-contiguous ranges reflect numbering layout; code must handle mixed ranges correctly.

### `die_cpus`
- **Purpose:** cpumask for CPUs in the same die as CPU 52.
- **Important value:** `00f00000,00f00000`.
- **Dependencies:** Kernel die topology support (newer topology levels).
- **Integration role:** Enables validation of die-level decomposition in generated capabilities.
- **Risks / study notes:** Die-level files may be absent on some kernels; tests using them are platform-version sensitive.

### `die_cpus_list`
- **Purpose:** Readable die membership list for CPU 52.
- **Important value:** `20-23,52-55`.
- **Dependencies:** Sysfs range-list conventions.
- **Integration role:** Confirms die-level sibling grouping aligns with mask representation.
- **Risks / study notes:** Small grouped ranges are useful sanity checks against core/package supersets.

### `die_id`
- **Purpose:** Die identifier for CPU 52.
- **Important value:** `6`.
- **Dependencies:** Kernel die ID numbering scheme.
- **Integration role:** Adds intermediate hierarchy level between core and package for capability modeling.
- **Risks / study notes:** Die IDs may not be contiguous across full system; avoid assumptions in consumers.

### `package_cpus`
- **Purpose:** cpumask of CPUs in same physical package/socket as CPU 52.
- **Important value:** `ffff0000,ffff0000`.
- **Dependencies:** Kernel package topology export.
- **Integration role:** Primary socket-level grouping input for libvirt host capabilities tests.
- **Risks / study notes:** Here it matches `core_siblings`; parser should tolerate equality across topology attributes.

### `package_cpus_list`
- **Purpose:** Readable package CPU set for CPU 52.
- **Important value:** `16-31,48-63`.
- **Dependencies:** Linux list-format parsing.
- **Integration role:** Companion to `package_cpus` for consistency checks in fixture-driven tests.
- **Risks / study notes:** Range parsing bugs can silently collapse topology width.

### `physical_package_id`
- **Purpose:** Socket/package numeric ID for CPU 52.
- **Important value:** `1`.
- **Dependencies:** Kernel physical package ID export.
- **Integration role:** Keys CPU 52 into package 1 when building capabilities XML.
- **Risks / study notes:** ID values are host-specific and not guaranteed dense from zero.

### `ppin`
- **Purpose:** Processor package identifier value exposed via sysfs for CPU/package context.
- **Important value:** `0x2b63d75919c401b`.
- **Dependencies:** Hardware/firmware support and kernel exposure of PPIN.
- **Integration role:** Present in fixture to ensure parser tolerates/handles optional topology-adjacent identifiers.
- **Risks / study notes:** Potentially sensitive/stable hardware identifier; should not be treated as portable across hosts.

### `thread_siblings`
- **Purpose:** cpumask of SMT thread siblings for CPU 52.
- **Important value:** `00100000,00100000`.
- **Dependencies:** SMT topology export in sysfs.
- **Integration role:** Verifies thread-level pairing during capability extraction.
- **Risks / study notes:** Same membership as `core_cpus` in this fixture; typical for SMT where a core has two threads.

### `thread_siblings_list`
- **Purpose:** Readable SMT sibling list for CPU 52.
- **Important value:** `20,52`.
- **Dependencies:** Kernel list format.
- **Integration role:** Human-readable assertion target for thread sibling parsing.
- **Risks / study notes:** Useful anchor file for validating mask interpretation throughout this topology directory.

