# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu35/topology/thread_siblings_list

Source group: `group-032087-7edc643e2cac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu35/topology/core_id`

**Purpose**
- Provides the Linux topology `core_id` value for logical CPU `35` in this libvirt test fixture.

**Important symbols / configuration**
- Value: `0`
- Semantics: CPU 35 is assigned to core ID 0 (core IDs are typically scoped within a package/socket, not globally unique).

**Dependencies**
- Read together with sibling topology files for the same CPU (`physical_package_id`, `thread_siblings_list`) and peer CPUs in the fixture.
- Consumed by libvirt host-CPU-data parsing tests that emulate `/sys/devices/system/cpu/.../topology/*`.

**Integration role**
- Contributes one field of the reconstructed host CPU topology used for test assertions.

**Risks**
- If inconsistent with sibling CPUs (especially CPU 39 in this case), topology reconstruction may fail or produce incorrect SMT/core grouping in tests.

**Study notes**
- Validate invariants: CPUs in the same SMT sibling set should share `core_id` and `physical_package_id`.


### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu35/topology/physical_package_id`

**Purpose**
- Encodes the socket/package membership for logical CPU `35` in the test dataset.

**Important symbols / configuration**
- Value: `3`
- Semantics: CPU 35 belongs to physical package (socket) 3.

**Dependencies**
- Interpreted with `core_id` and sibling/thread info to build full CPU topology.
- Must align with other CPUs in the same package in this fixture.

**Integration role**
- Used by topology parsing logic to group cores/threads under the correct socket during tests.

**Risks**
- Mismatch against related CPUs can cause wrong socket-level grouping and broken expected test topology.

**Study notes**
- Check that paired thread sibling CPU (`39`) and other same-core entries also report package `3`.


### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu35/topology/thread_siblings_list`

**Purpose**
- Defines SMT thread siblings for logical CPU `35` in Linux list format.

**Important symbols / configuration**
- Value: `35,39`
- Semantics: CPU 35 and CPU 39 are hardware threads of the same core.

**Dependencies**
- Should be symmetric with CPU 39’s `thread_siblings_list`.
- Combined with `core_id` and `physical_package_id` to verify core/thread relationships.

**Integration role**
- Critical for testing libvirt’s detection of hyperthreading/SMT relationships from sysfs-style data.

**Risks**
- Asymmetry (e.g., CPU 39 not listing `35,39`) or formatting drift can break parser expectations or invalidate test topology assumptions.

**Study notes**
- Confirm set-level consistency: sibling list, shared core ID, and shared package ID should all agree across sibling CPUs.

