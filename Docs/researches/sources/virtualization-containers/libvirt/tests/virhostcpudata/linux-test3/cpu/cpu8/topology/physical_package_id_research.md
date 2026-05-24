# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu8/topology/physical_package_id

Source group: `group-031907-737fa1187ade`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu8/topology/core_id`

**Purpose**
- Encodes the Linux sysfs `core_id` value for logical CPU `cpu8` in a libvirt host-CPU test fixture.

**Important symbols/configuration**
- Value: `2`
- Interpreted as: logical CPU 8 belongs to core index `2` (within its package/socket namespace as reported by kernel topology).

**Dependencies**
- Mirrors kernel-exported topology semantics from `/sys/devices/system/cpu/cpu8/topology/core_id`.
- Consumed by libvirt test logic that reconstructs CPU topology from captured host data.

**Integration role**
- Participates in validating libvirt’s CPU topology parsing/modeling for the `linux-test3` dataset.
- Combined with sibling topology files (e.g., package/socket IDs, thread siblings) to form expected host layout.

**Risks**
- Topology IDs are kernel/platform dependent; fixture drift vs parser assumptions can cause brittle tests.
- Misreading `core_id` as globally unique (it is often only meaningful within a package) can produce wrong topology grouping.

**Study notes**
- Read together with `physical_package_id` for the same CPU to identify `(package, core)` tuple membership.
- Useful to cross-check against sibling/thread maps when diagnosing topology-related test failures.

---

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu8/topology/physical_package_id`

**Purpose**
- Stores the Linux sysfs `physical_package_id` for logical CPU `cpu8` in the same libvirt test snapshot.

**Important symbols/configuration**
- Value: `0`
- Interpreted as: CPU 8 is on physical package/socket `0`.

**Dependencies**
- Reflects `/sys/devices/system/cpu/cpu8/topology/physical_package_id` semantics.
- Used with `core_id` and other topology metadata by libvirt test code.

**Integration role**
- Anchors socket-level placement in test topology reconstruction.
- Helps verify libvirt correctly groups CPUs into NUMA/socket hierarchy where applicable.

**Risks**
- Platforms with nonstandard numbering or virtualization layers may expose unexpected package IDs.
- Incorrect fixture values can mask or falsely report parser regressions in socket detection.

**Study notes**
- Together with `core_id=2`, this identifies CPU 8 as belonging to core 2 on socket 0 in this fixture.
- Keep in mind this file alone does not indicate SMT/thread relationships or NUMA node placement.

