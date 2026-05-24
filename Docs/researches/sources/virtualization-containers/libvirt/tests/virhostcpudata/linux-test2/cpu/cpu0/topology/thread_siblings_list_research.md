# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test2/cpu/cpu0/topology/thread_siblings_list

Source group: `group-031809-066c6285a2f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test2/cpu/cpu0/topology/core_id`

- **Purpose:** Test fixture value mirroring Linux sysfs CPU topology for `cpu0` core identity.
- **Important symbol/config:** Value is `0` (core ID of logical CPU 0).
- **Dependencies:** Consumed with sibling/package topology files in the same fixture tree; behavior depends on libvirt test readers that parse sysfs-like layouts.
- **Integration role:** Helps libvirt tests validate host CPU topology parsing and mapping logic.
- **Risks:** By itself, `0` is ambiguous unless consistent with sibling/package metadata; drift across related fixture files can cause misleading test outcomes.
- **Study notes:** Compare with `thread_siblings_list`, `core_siblings_list`, and `physical_package_id` for coherence checks.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test2/cpu/cpu0/topology/core_siblings_list`

- **Purpose:** Encodes CPUs sharing package-level/core-sibling relationship with `cpu0` in fixture data.
- **Important symbol/config:** Value `0-1` indicates logical CPUs 0 and 1 are in the same core-sibling mask/domain.
- **Dependencies:** Interpreted alongside `thread_siblings_list` and package/core IDs; relies on parser support for range syntax.
- **Integration role:** Exercises libvirt handling of sibling masks/lists during topology discovery.
- **Risks:** If interpreted as SMT siblings instead of package/core domain, tests may assert wrong topology; range parsing bugs (`0-1`) are a common edge.
- **Study notes:** Verify semantic expectations in adjacent test cases to confirm whether this fixture models package mask vs per-core SMT.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test2/cpu/cpu0/topology/physical_package_id`

- **Purpose:** Fixture field for socket/package membership of `cpu0`.
- **Important symbol/config:** Value `0` (CPU belongs to physical package/socket 0).
- **Dependencies:** Must align with sibling masks and other CPUs’ package IDs in `linux-test2`.
- **Integration role:** Supports validation of libvirt socket-level topology reconstruction.
- **Risks:** Single-socket value can hide multi-socket handling bugs unless complemented by other fixture entries.
- **Study notes:** Cross-check with other `cpuN/topology/physical_package_id` files in the same dataset for distribution pattern.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test2/cpu/cpu0/topology/thread_siblings_list`

- **Purpose:** Fixture value for SMT/thread sibling set of logical `cpu0`.
- **Important symbol/config:** Value `0` (no sibling listed beyond itself, implying no SMT pair for this CPU in this fixture view).
- **Dependencies:** Should be interpreted with `core_id` and `core_siblings_list`; depends on list parser behavior.
- **Integration role:** Lets tests distinguish thread-level sibling topology from broader sibling masks.
- **Risks:** Potential apparent tension with `core_siblings_list=0-1`; if intentional, tests parser semantics, but if accidental, can create confusing topology expectations.
- **Study notes:** Inspect `cpu1/topology/thread_siblings_list` in the same fixture to determine whether SMT is disabled, asymmetric, or modeled via different fields.

