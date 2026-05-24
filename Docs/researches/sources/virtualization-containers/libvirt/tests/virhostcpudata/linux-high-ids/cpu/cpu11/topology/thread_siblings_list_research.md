# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu11/topology/thread_siblings_list

Source group: `group-031180-8cb6025e79c5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu11/topology/core_id`

- **Purpose**: Provides mock sysfs topology data for logical CPU `cpu11`, specifically its `core_id`.
- **Important value/config**: `4095` (very high core ID), likely chosen to stress-test handling of large topology identifiers.
- **Dependencies**: Read by libvirt host CPU data collection/parsing tests that traverse `cpu*/topology/*`.
- **Integration role**: Works with sibling/package files in the same `cpu11/topology` directory to form a coherent synthetic CPU topology snapshot.
- **Risks**: Code that assumes small/packed core IDs, 8-bit/16-bit bounds, or sequential numbering may mis-handle this.
- **Study notes**: In Linux sysfs, `core_id` identifies a core within a package; it is not guaranteed to be small or contiguous.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu11/topology/core_siblings_list`

- **Purpose**: Encodes CPUs that share the same physical package as `cpu11`.
- **Important value/config**: `8-15` (range notation); includes `cpu11`, implying package-level sibling set of eight logical CPUs.
- **Dependencies**: Parsed by topology mask/list parsers in tests; depends on correct handling of Linux list syntax (`N-M` ranges).
- **Integration role**: Cross-checks package-level grouping against `physical_package_id` and per-CPU topology files.
- **Risks**: Parsers that only support comma-separated integers (no ranges) or expect singletons can fail.
- **Study notes**: `core_siblings_list` is package/socket scope, broader than thread sibling scope.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu11/topology/physical_package_id`

- **Purpose**: Supplies package/socket ID for `cpu11` in this high-ID test fixture.
- **Important value/config**: `6143` (high package ID) to validate robustness against large nontrivial identifiers.
- **Dependencies**: Consumed with `core_siblings_list` and other CPUs’ package IDs for host topology synthesis in tests.
- **Integration role**: Anchors `cpu11` into a specific package when libvirt builds NUMA/package/core/thread relationships.
- **Risks**: Implicit assumptions that package IDs are low, dense, or fit narrower integer types.
- **Study notes**: Linux `physical_package_id` can be platform-dependent and non-contiguous; test fixtures often exaggerate IDs to catch parser assumptions.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu11/topology/thread_siblings_list`

- **Purpose**: Defines SMT/hyperthread sibling set for `cpu11`.
- **Important value/config**: `10-11`, indicating `cpu11` is paired with `cpu10` as thread siblings.
- **Dependencies**: Parsed by CPU thread-topology logic; expected to align with per-CPU `core_id` relationships across sibling CPUs.
- **Integration role**: Provides fine-grained (thread-level) topology distinct from package-level siblings, enabling validation of thread/core mapping logic.
- **Risks**: Confusion between thread-sibling and core/package-sibling semantics; range parsing edge cases.
- **Study notes**: `thread_siblings_list` typically represents logical CPUs sharing one physical core; useful for pinning/placement policy tests.

