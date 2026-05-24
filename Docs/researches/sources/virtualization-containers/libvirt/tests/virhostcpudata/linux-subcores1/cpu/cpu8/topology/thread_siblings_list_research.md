# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu8/topology/thread_siblings_list

Source group: `group-031402-1e3b1cecc111`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu8/topology/core_id`
- Purpose: Test fixture value for Linux CPU topology (`/sys/.../cpu8/topology/core_id`) used by libvirt host CPU data tests.
- Important symbol/config: `40` indicates logical CPU 8 is mapped to core ID 40 in this synthetic dataset.
- Dependencies: Consumed with sibling/package topology files in the same `cpu8/topology` directory.
- Integration role: Helps libvirt test parsing and grouping logic for cores, especially non-trivial numbering under the `linux-subcores1` scenario.
- Risks: If inconsistent with sibling lists, tests may validate impossible topology or fail for the wrong reason.
- Study notes: Core IDs are not required to match CPU index; this fixture appears intentionally non-linear.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu8/topology/core_siblings_list`
- Purpose: Fixture for core-sibling mask/list (`core_siblings_list`) for CPU 8.
- Important symbol/config: `0,8,16,24,32` means CPU 8 is in a package-level sibling set with those logical CPUs.
- Dependencies: Must align with `physical_package_id` and overall per-CPU topology files across the dataset.
- Integration role: Exercises libvirt’s handling of sibling expansion and package/core relationship parsing.
- Risks: Mismatch with package IDs or missing reciprocal entries in peer CPUs can create asymmetric topology data.
- Study notes: This list is broader than thread siblings; it likely represents shared package scope rather than SMT-only pairing.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu8/topology/physical_package_id`
- Purpose: Fixture for socket/package mapping of CPU 8.
- Important symbol/config: `0` assigns CPU 8 to physical package (socket) 0.
- Dependencies: Should be consistent with `core_siblings_list` members and other CPUs in package 0.
- Integration role: Enables tests that verify libvirt’s socket/package detection from Linux sysfs topology.
- Risks: Wrong package ID can silently alter NUMA/socket interpretation in tests.
- Study notes: Package ID is a key anchor for interpreting sibling groups and CPU placement.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores1/cpu/cpu8/topology/thread_siblings_list`
- Purpose: Fixture for SMT thread sibling list of CPU 8.
- Important symbol/config: `8` indicates no other SMT sibling is listed for this logical CPU in this scenario.
- Dependencies: Interpreted alongside `core_id`; a single-entry thread list implies one thread per core (or disabled SMT in fixture terms).
- Integration role: Validates libvirt behavior when thread sibling sets are singleton, which affects topology/thread counting logic.
- Risks: If other CPUs claim multi-thread siblings while this entry remains singleton, test data consistency can break.
- Study notes: This file is useful for edge-case coverage where core and package groupings exist without SMT pairing.

