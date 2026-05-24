# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu104/topology/thread_siblings_list

Source group: `group-031442-b53136dadd1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu104/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology parsing tests (`virhostcpudata`) in libvirt.
- **Important symbol/config**: `core_id = 2152` (logical core identifier as exposed by sysfs).
- **Dependencies**: Read together with sibling/package files under the same `cpu104/topology/` directory.
- **Integration role**: Helps validate that libvirt correctly maps CPU `104` to a specific core identity in the `linux-subcores2` synthetic host dataset.
- **Risks**: If this value is inconsistent with sibling/package fixtures, topology validation tests may fail or hide parser regressions.
- **Study notes**: Treat as data, not code logic; correctness is relational across topology files.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu104/topology/core_siblings_list`

- **Purpose**: Encodes the CPU set sharing the same core-sibling domain for CPU `104`.
- **Important symbol/config**: `core_siblings_list = 80,88,96,104,112`.
- **Dependencies**: Interpreted with `thread_siblings_list`, `core_id`, and `physical_package_id` in this CPU fixture tree.
- **Integration role**: Exercises libvirt’s parsing/normalization of comma-separated CPU lists from Linux topology sysfs.
- **Risks**: Formatting or membership mismatches can break assumptions in test expectations around socket/core grouping.
- **Study notes**: This list implies a grouped topology model (likely subcore/SMT-related test scenario), not a single-thread-only core view.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu104/topology/physical_package_id`

- **Purpose**: Provides package/socket identifier for CPU `104` in the fixture.
- **Important symbol/config**: `physical_package_id = 16`.
- **Dependencies**: Cross-checked with sibling/package-level data from other CPUs in `linux-subcores2`.
- **Integration role**: Used by host topology discovery tests to verify package-level grouping logic.
- **Risks**: A wrong package ID can cause higher-level NUMA/socket topology assertions to become invalid.
- **Study notes**: Distinct from `core_id`; package ID is a coarser grouping boundary.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu104/topology/thread_siblings_list`

- **Purpose**: Defines SMT thread siblings for CPU `104`.
- **Important symbol/config**: `thread_siblings_list = 104` (singleton list).
- **Dependencies**: Compared against `core_siblings_list` and per-CPU topology fixtures.
- **Integration role**: Validates libvirt behavior when a CPU has no additional thread sibling entries (effectively one visible thread in this context).
- **Risks**: If parser/test logic assumes multi-entry SMT lists, singleton handling bugs may surface.
- **Study notes**: Useful edge case for thread-topology parsing: list format is preserved even when only one CPU is present.

