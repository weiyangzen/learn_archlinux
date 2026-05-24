# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu11/topology/thread_siblings_list

Source group: `group-029924-79bb9df59025`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu11/topology/core_id`
- **Purpose**: Fixture value for CPU11’s core index within its package/die in a mocked Linux `sysfs` topology tree.
- **Key config/symbols**: `0` means this logical CPU is mapped to core ID 0 (local to its package/die namespace).
- **Dependencies**: Consumed with sibling topology files (`die_id`, `physical_package_id`, `thread_siblings_list`) by libvirt test code that emulates host CPU discovery.
- **Integration role**: Helps `vircaps2xml` tests validate how libvirt builds capability XML from Linux topology input.
- **Risks**: If inconsistent with sibling files, tests may model impossible topology or silently validate incorrect parser assumptions.
- **Study notes**: `core_id=0` plus `thread_siblings_list=11` suggests CPU11 is a single-thread representation of that core in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu11/topology/die_id`
- **Purpose**: Fixture die identifier for CPU11.
- **Key config/symbols**: `0` indicates CPU11 belongs to die 0 within its physical package.
- **Dependencies**: Interpreted alongside `physical_package_id` and per-CPU topology files across the fixture tree.
- **Integration role**: Supports validation of package/die/core hierarchy serialization in generated capabilities XML.
- **Risks**: Die numbering is topology-scoped; mixing conventions across CPUs can cause subtle grouping errors in test expectations.
- **Study notes**: Here, die granularity is present but effectively flat (`die_id=0`), likely simplifying HMAT-related test topology.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu11/topology/physical_package_id`
- **Purpose**: Fixture socket/package assignment for logical CPU11.
- **Key config/symbols**: `11` maps CPU11 to physical package 11.
- **Dependencies**: Must align with package IDs used by other CPUs in the same fixture to produce coherent multi-socket topology.
- **Integration role**: Drives high-level socket grouping in `vircaps2xml` output, relevant for NUMA/HMAT capability layout checks.
- **Risks**: Non-sequential or sparse package IDs are valid but can expose parser assumptions; misalignment can break expected XML structure.
- **Study notes**: Package ID matching CPU index (`11`) hints this fixture may emulate many single-core packages or intentionally sparse topology.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu11/topology/thread_siblings_list`
- **Purpose**: Fixture SMT sibling list for logical CPU11.
- **Key config/symbols**: `11` means only CPU11 is in its thread-sibling set (no hyperthread peer listed).
- **Dependencies**: Correlates with `core_id` and any sibling maps (`thread_siblings`, if present elsewhere) used by topology parsing logic.
- **Integration role**: Confirms libvirt handles single-thread cores correctly when deriving CPU topology from Linux-style sibling lists.
- **Risks**: If sibling lists are asymmetric across CPUs, parser behavior may differ from kernel expectations; can invalidate topology realism.
- **Study notes**: Single-entry sibling list is a common fixture pattern to represent SMT-disabled or 1-thread-per-core environments.

