# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu88/topology/thread_siblings_list

Source group: `group-031595-918decea9f99`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu88/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology test data; records the core identifier for logical CPU 88.
- **Important symbols/configuration**: `2096` (core ID).
- **Dependencies**: Consumed with sibling/package topology files in the same `cpu88/topology/` directory.
- **Integration role**: Helps libvirt test logic verify parsing/mapping of per-CPU core IDs from sysfs-like data.
- **Risks**: If this value is inconsistent with sibling/package fixtures, topology grouping assertions can fail or mask parser bugs.
- **Study notes**: Core ID is a large non-sequential value, useful for testing code that must not assume compact numbering.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu88/topology/core_siblings_list`

- **Purpose**: Defines the CPUs that share the same core-sibling domain with CPU 88 in this fixture set.
- **Important symbols/configuration**: `80,88,96,104,112`.
- **Dependencies**: Interpreted alongside `core_id`, `thread_siblings_list`, and package ID data.
- **Integration role**: Validates libvirt handling of multi-CPU sibling masks/lists and non-trivial core grouping.
- **Risks**: Mismatch with other CPUs’ reciprocal sibling lists could create asymmetric topology in tests.
- **Study notes**: List size (`5` entries) suggests subcore/SMT modeling beyond simple pair-based sibling expectations.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu88/topology/physical_package_id`

- **Purpose**: Fixture value for socket/package assignment of logical CPU 88.
- **Important symbols/configuration**: `16` (physical package/socket ID).
- **Dependencies**: Used with core/thread sibling data to reconstruct full topology hierarchy.
- **Integration role**: Supports tests that check package-level grouping and CPU locality classification.
- **Risks**: Incorrect package ID can cause false failures in NUMA/socket-aware topology tests.
- **Study notes**: High package index reinforces that test data likely stresses non-small, non-default numbering.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu88/topology/thread_siblings_list`

- **Purpose**: Captures thread siblings for CPU 88 in sysfs-style topology fixtures.
- **Important symbols/configuration**: `88` only.
- **Dependencies**: Cross-checked with `core_siblings_list` and `core_id` to infer SMT/threading behavior.
- **Integration role**: Ensures parser handles singleton thread-sibling lists (no paired hyperthread sibling).
- **Risks**: If code assumes at least two thread siblings under SMT, this fixture can expose that bug.
- **Study notes**: Singleton value implies either SMT disabled for this logical CPU context or topology mode where thread sibling set is one.

