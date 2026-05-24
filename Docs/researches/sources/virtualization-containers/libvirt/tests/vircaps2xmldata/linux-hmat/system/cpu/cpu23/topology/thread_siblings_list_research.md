# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu23/topology/thread_siblings_list

Source group: `group-029989-e4525ba49104`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu23/topology/core_id`

- **Purpose**: Test-fixture sysfs leaf giving CPU23’s core index within its die/package topology.
- **Key value/symbol**: `0` (core ID).
- **Dependencies**: Read together with sibling topology files (`die_id`, `physical_package_id`, `thread_siblings_list`) under the same `cpu23` directory.
- **Integration role**: Feeds libvirt capability-parsing tests (`vircaps2xml`) that reconstruct CPU topology from Linux-like test data.
- **Risks**: On its own, `core_id=0` is ambiguous; correctness depends on consistency with other CPUs’ `core_id` values.
- **Study notes**: Suggests CPU23 is modeled as core 0 of its local package/die in this synthetic dataset.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu23/topology/die_id`

- **Purpose**: Encodes die index for CPU23 in test sysfs topology.
- **Key value/symbol**: `0` (die ID).
- **Dependencies**: Must align with package/core assignments and any die-aware logic in parser tests.
- **Integration role**: Contributes to hierarchical CPU placement when generating expected capabilities XML.
- **Risks**: If other CPUs expected in same package use different die modeling, parser output may diverge from expected XML.
- **Study notes**: Indicates single die (or die 0) for this package in fixture semantics.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu23/topology/physical_package_id`

- **Purpose**: Provides socket/package identifier for CPU23.
- **Key value/symbol**: `23` (physical package ID).
- **Dependencies**: Cross-file dependency with all other `cpu*/topology/physical_package_id` entries; package grouping logic depends on global consistency.
- **Integration role**: Drives socket-level topology reconstruction in capability detection tests.
- **Risks**: `23` is unusually high if interpreted as socket count; could represent intentionally sparse/synthetic numbering. Misreading this as contiguous IDs could break assumptions.
- **Study notes**: Treat IDs as labels, not guaranteed dense ranges.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu23/topology/thread_siblings_list`

- **Purpose**: Lists logical CPUs sharing the same core/thread sibling set for CPU23.
- **Key value/symbol**: `23` (only itself listed).
- **Dependencies**: Should match SMT expectations and sibling masks/lists for other CPUs if present in fixture.
- **Integration role**: Used by topology parser to infer SMT/threading relationships in generated host capabilities.
- **Risks**: Single-entry sibling list implies no SMT pair for CPU23; if other topology files imply multi-thread cores, this becomes inconsistent.
- **Study notes**: Fixture models CPU23 as a standalone thread in its core (no hyperthread sibling).

