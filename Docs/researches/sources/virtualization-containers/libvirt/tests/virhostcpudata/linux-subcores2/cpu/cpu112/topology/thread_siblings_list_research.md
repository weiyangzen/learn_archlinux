# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu112/topology/thread_siblings_list

Source group: `group-031452-8b68dca72ce9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu112/topology/core_id`

- **Purpose**: Encodes the Linux CPU topology `core_id` for logical CPU `112` in a libvirt host-CPU test fixture.
- **Important symbol/configuration**: Value is `2160` (core identifier as exposed by sysfs).
- **Dependencies**: Interpreted alongside sibling/package files in the same `topology/` directory and any parser consuming Linux-style sysfs snapshots.
- **Integration role**: Helps libvirt tests validate topology parsing and mapping logic for subcore/sibling scenarios.
- **Risks**: `core_id` semantics are platform/kernel dependent; assuming contiguous or small IDs can break parsers.
- **Study notes**: Compare this ID with nearby CPUs in the fixture to verify whether libvirt logic treats `core_id` as opaque (recommended) vs arithmetic.

---

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu112/topology/core_siblings_list`

- **Purpose**: Defines CPUs in the same core-sibling domain for CPU `112`.
- **Important symbol/configuration**: `80,88,96,104,112`.
- **Dependencies**: Must be coherent with `thread_siblings_list`, package ID, and other CPUs’ reciprocal sibling lists.
- **Integration role**: Drives test expectations for sibling-mask parsing and CPU grouping behavior.
- **Risks**: Non-reciprocal or inconsistent lists across fixture files can create false failures or mask real parser bugs.
- **Study notes**: Validate symmetry (each listed CPU should include `112` in its corresponding sibling list) when auditing fixture integrity.

---

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu112/topology/physical_package_id`

- **Purpose**: Records socket/package membership for CPU `112`.
- **Important symbol/configuration**: Package ID `16`.
- **Dependencies**: Consumed with per-CPU package IDs across the fixture to build socket-level topology.
- **Integration role**: Supports tests that verify libvirt’s package/socket aggregation from sysfs-like input.
- **Risks**: Hardcoded expectations tied to specific package numbering may be brittle across architectures.
- **Study notes**: Treat as label data; correctness depends on consistency across all CPUs in this fixture, not numeric magnitude.

---

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu112/topology/thread_siblings_list`

- **Purpose**: Specifies SMT thread siblings for logical CPU `112`.
- **Important symbol/configuration**: Value `112` only (singleton sibling set).
- **Dependencies**: Should align with `core_siblings_list` and test scenario intent (e.g., no SMT pairing for this logical CPU view).
- **Integration role**: Lets tests exercise code paths where a CPU has no additional thread sibling entries.
- **Risks**: If other topology files imply multi-thread cores, a singleton thread list could indicate fixture mismatch.
- **Study notes**: Useful edge case for verifying parser behavior when `thread_siblings_list` is singular rather than multi-CPU.

