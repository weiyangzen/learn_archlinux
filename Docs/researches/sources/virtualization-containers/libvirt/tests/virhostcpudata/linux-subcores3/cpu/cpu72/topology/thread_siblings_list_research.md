# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu72/topology/thread_siblings_list

Source group: `group-031762-8fce85580e37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu72/topology/core_id`
- **Purpose**: Test-fixture input mirroring Linux sysfs CPU topology for logical CPU `72`; gives its kernel-reported core identifier.
- **Important symbol/config**: Value `232` (`core_id`).
- **Dependencies**: Consumed by libvirt host CPU topology parsing tests that read per-CPU files under `.../topology/`.
- **Integration role**: Helps verify mapping of logical CPUs to cores in the `linux-subcores3` scenario.
- **Risks**: `core_id` numbering is platform-specific and non-contiguous; tests must validate relationships, not assume dense IDs.
- **Study notes**: Compare with sibling lists and package ID to confirm expected grouping logic.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu72/topology/core_siblings_list`
- **Purpose**: Encodes CPUs considered in the same core-sibling mask domain for CPU `72` in this fixture.
- **Important symbol/config**: Value `40,48,56,68,72`.
- **Dependencies**: Parsed as a cpulist by topology code/tests; semantics follow Linux sysfs `core_siblings_list`.
- **Integration role**: Validates that libvirt correctly interprets sibling masks for scheduling/topology reasoning in subcore-style layouts.
- **Risks**: Meaning of sibling domains can vary by architecture/kernel behavior; brittle expectations if tests overfit one platform model.
- **Study notes**: Check consistency against `thread_siblings_list` (here singleton) to distinguish broad core/package domain vs SMT thread domain.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu72/topology/physical_package_id`
- **Purpose**: Provides socket/package membership for logical CPU `72`.
- **Important symbol/config**: Value `1` (`physical_package_id`).
- **Dependencies**: Used with per-CPU topology fields to reconstruct NUMA/socket topology in tests.
- **Integration role**: Ensures libvirt correctly assigns this CPU to package/socket 1.
- **Risks**: Package IDs are host-dependent labels; code/tests should avoid assuming package IDs start at 0 or are contiguous.
- **Study notes**: Correlate with other CPUs in fixture to verify package-level partitioning.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu72/topology/thread_siblings_list`
- **Purpose**: Defines SMT thread siblings for logical CPU `72`.
- **Important symbol/config**: Value `72` (singleton list).
- **Dependencies**: Parsed by CPU-topology test code expecting Linux cpulist format.
- **Integration role**: Indicates no additional SMT sibling for this logical CPU in fixture terms; useful for validating non-SMT or SMT-disabled handling.
- **Risks**: Easy to misread as missing data; singleton is valid and semantically meaningful.
- **Study notes**: Contrast with multi-entry `core_siblings_list` to understand hierarchy levels captured by the fixture.

