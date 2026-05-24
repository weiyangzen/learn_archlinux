# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu20/topology/physical_package_id

Source group: `group-031841-f584f18cc6cb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu20/topology/core_id`

- **Purpose**: Test-fixture value for CPU topology in libvirt’s `virhostcpudata` Linux test dataset (`linux-test3`), specifically CPU `cpu20`.
- **Important symbol/configuration**: Value is `5`, representing the logical CPU’s **core ID** within its package (as modeled by this fixture).
- **Dependencies**: Interpreted together with sibling topology files (notably `physical_package_id`, and typically other topology attributes in the same directory tree).
- **Integration role**: Used by topology parsing/normalization tests to validate how libvirt maps per-CPU sysfs-style topology data into internal host CPU models.
- **Risks**:  
  - If this value drifts from related fixture files, tests may fail or validate an inconsistent topology model.  
  - Single-value fixture files are easy to edit incorrectly without noticing cross-file constraints.
- **Study notes**: Treat this as atomic input data, not logic; correctness depends on consistency across the full `cpu20/topology/` fixture set.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu20/topology/physical_package_id`

- **Purpose**: Companion test-fixture value defining CPU `cpu20`’s package/socket membership in the same libvirt host-CPU dataset.
- **Important symbol/configuration**: Value is `0`, indicating **physical package (socket) ID 0** in fixture terms.
- **Dependencies**: Must align with `core_id` and other CPUs’ package IDs in `linux-test3` to represent a coherent multi-core/socket topology.
- **Integration role**: Supports test verification of package-level grouping and socket-aware CPU topology handling in libvirt.
- **Risks**:  
  - Inconsistent package IDs across CPUs can invalidate expected NUMA/socket grouping behavior in tests.  
  - Small scalar fixtures can hide semantic errors until higher-level topology assertions run.
- **Study notes**: Read alongside neighboring CPU entries (e.g., other `cpu*/topology/physical_package_id`) to understand the intended socket layout of `linux-test3`.

