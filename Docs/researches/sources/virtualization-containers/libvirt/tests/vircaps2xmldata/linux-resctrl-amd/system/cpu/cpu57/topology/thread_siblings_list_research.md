# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu57/topology/thread_siblings_list

Source group: `group-030429-b4263920b6e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu57/topology/cluster_cpus`
- **Purpose:** Sysfs-style cpumask for CPUs in `cpu57`’s cluster.
- **Important value:** `02000000,02000000` (hex mask split across two 32-bit words).
- **Dependencies:** Must agree with `cluster_cpus_list` (`25,57`).
- **Integration role:** Input fixture for libvirt topology parsing in `vircaps2xmldata` AMD/resctrl test data.
- **Risks:** Bit-order/word-order parsing bugs can mis-map CPU IDs.
- **Study note:** Validate mask↔list round-trip in parser tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu57/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list for cluster membership.
- **Important value:** `25,57` indicates paired logical CPUs.
- **Dependencies:** Canonical textual counterpart to `cluster_cpus` mask.
- **Integration role:** Used by code paths preferring list format over raw masks.
- **Risks:** Divergence from mask file creates ambiguous topology in tests.
- **Study note:** Compare list normalization behavior (ordering, deduplication).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu57/topology/cluster_id`
- **Purpose:** Numeric cluster identifier for this CPU.
- **Important value:** `65535` (often a sentinel/“no cluster” style value in kernel topology exports).
- **Dependencies:** Interpreted alongside cluster membership files.
- **Integration role:** Exercises parser handling of large/sentinel IDs.
- **Risks:** Treating `65535` as regular cluster ID vs special-case can change XML output.
- **Study note:** Confirm libvirt behavior for sentinel-like cluster IDs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu57/topology/core_cpus`
- **Purpose:** Cpumask for logical CPUs sharing the same core as `cpu57`.
- **Important value:** `02000000,02000000`.
- **Dependencies:** Must match `core_cpus_list` and `thread_siblings`.
- **Integration role:** Encodes SMT/thread pairing in fixture.
- **Risks:** Incorrect interpretation can break core/thread topology modeling.
- **Study note:** Track whether parser prefers `core_*` or `thread_*` fields when both exist.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu57/topology/core_cpus_list`
- **Purpose:** Text list of CPUs in the same core.
- **Important value:** `25,57`.
- **Dependencies:** Should be equivalent to `core_cpus` mask.
- **Integration role:** Supports readable validation of SMT pairing.
- **Risks:** Inconsistent serialization between mask/list may hide fixture errors.
- **Study note:** Ensure test harness checks both representations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu57/topology/core_id`
- **Purpose:** Core index within package/die topology.
- **Important value:** `25`.
- **Dependencies:** Interacts with `core_cpus_list` and higher-level sibling/package data.
- **Integration role:** Feeds per-CPU core numbering in capability XML.
- **Risks:** Assumptions about contiguous core IDs can fail on real hardware layouts.
- **Study note:** Verify libvirt does not require zero-based dense IDs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu57/topology/core_siblings`
- **Purpose:** Cpumask of CPUs sharing a package-level sibling domain.
- **Important value:** `ffff0000,ffff0000`.
- **Dependencies:** Must match `core_siblings_list` and usually `package_cpus`.
- **Integration role:** Encodes package scope for scheduling/cache/topology awareness.
- **Risks:** Wide masks are common parser edge cases (range compression, width assumptions).
- **Study note:** Confirm 64-CPU bitmap handling (two-word mask) is stable.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu57/topology/core_siblings_list`
- **Purpose:** List-form package sibling domain.
- **Important value:** `16-31,48-63` (32 logical CPUs).
- **Dependencies:** Textual equivalent of `core_siblings`.
- **Integration role:** Helps assert correct CPU range parsing in tests.
- **Risks:** Range parsing bugs (`a-b,c-d`) can silently drop CPUs.
- **Study note:** Cross-check with `package_cpus_list` (identical here).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu57/topology/die_cpus`
- **Purpose:** Cpumask for CPUs in the same die as `cpu57`.
- **Important value:** `0f000000,0f000000`.
- **Dependencies:** Must align with `die_cpus_list` and `die_id`.
- **Integration role:** Tests die-level topology export/consumption.
- **Risks:** Die support varies by kernel/arch; parsers may under-handle absent vs present die data.
- **Study note:** Verify die scope is narrower than package scope in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu57/topology/die_cpus_list`
- **Purpose:** Human-readable die membership list.
- **Important value:** `24-27,56-59` (8 logical CPUs).
- **Dependencies:** Should equal `die_cpus` mask.
- **Integration role:** Aids deterministic XML generation for die groupings.
- **Risks:** Off-by-one range parsing errors at boundaries.
- **Study note:** Compare die ranges across neighboring CPU fixtures for consistency.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu57/topology/die_id`
- **Purpose:** Die identifier containing `cpu57`.
- **Important value:** `7`.
- **Dependencies:** Interpreted with `die_cpus*` files.
- **Integration role:** Drives `<die_id>`-like topology fields in capabilities output.
- **Risks:** Mis-associating die ID with package/global namespace may skew grouping.
- **Study note:** Confirm whether IDs are package-local or machine-global in parser logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu57/topology/package_cpus`
- **Purpose:** Cpumask of all logical CPUs in physical package/socket.
- **Important value:** `ffff0000,ffff0000`.
- **Dependencies:** Should match `package_cpus_list`, and here equals `core_siblings`.
- **Integration role:** Core socket-level topology input for capability emission.
- **Risks:** Large masks expose fixed-width assumptions.
- **Study note:** Equality with `core_siblings` suggests package sibling domain in this kernel export.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu57/topology/package_cpus_list`
- **Purpose:** List form of package membership.
- **Important value:** `16-31,48-63`.
- **Dependencies:** Must correspond to `package_cpus`.
- **Integration role:** Enables easier expected-value checks in tests.
- **Risks:** Parser may reorder/compress ranges differently than fixture expectations.
- **Study note:** Useful baseline to verify socket partitioning across CPU directories.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu57/topology/physical_package_id`
- **Purpose:** Socket/package index for `cpu57`.
- **Important value:** `1`.
- **Dependencies:** Combines with `package_cpus*` to define package topology.
- **Integration role:** Feeds NUMA/socket labeling in libvirt capabilities.
- **Risks:** Confusing package ID with NUMA node ID can produce wrong host topology.
- **Study note:** Check adjacent CPUs for same package ID continuity.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu57/topology/ppin`
- **Purpose:** Processor Package Identifier (hardware package-unique ID).
- **Important value:** `0x2b63d75919c401b`.
- **Dependencies:** Optional topology/security-related field; kernel availability varies.
- **Integration role:** Fixture ensures parser tolerates/preserves PPIN when present.
- **Risks:** PPIN may be privileged/redacted on some systems; tests should not assume universal presence.
- **Study note:** Confirm whether libvirt consumes or ignores PPIN in `vircaps2xml` path.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu57/topology/thread_siblings`
- **Purpose:** Cpumask of SMT thread siblings for `cpu57`.
- **Important value:** `02000000,02000000`.
- **Dependencies:** Must match `thread_siblings_list`; aligns with `core_cpus*`.
- **Integration role:** Primary SMT topology input in many Linux parsers.
- **Risks:** If thread/core sibling semantics diverge across kernels, tests may become brittle.
- **Study note:** Validate precedence between `thread_siblings` and `core_cpus` in code.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu57/topology/thread_siblings_list`
- **Purpose:** Text list of SMT siblings for `cpu57`.
- **Important value:** `25,57`.
- **Dependencies:** Equivalent to `thread_siblings` mask.
- **Integration role:** Readable assertion target for SMT pairing.
- **Risks:** Inconsistency with `core_cpus_list` would indicate malformed fixture or parser assumptions.
- **Study note:** This file confirms a 2-thread core model for this CPU in the snapshot.

