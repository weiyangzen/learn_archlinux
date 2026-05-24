# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu104/topology/thread_siblings_list

Source group: `group-031623-b222f5910d20`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu104/topology/core_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu104/topology/core_id)
- Purpose: Fixture value for Linux CPU topology (`sysfs`) used by libvirt host CPU data tests.
- Important symbol/configuration: `2152` (logical core identifier as exposed by kernel topology files).
- Dependencies: Consumed together with sibling/package topology files under the same `cpu104/topology/` directory.
- Integration role: Helps test parser/normalization logic that reconstructs host topology from per-CPU files.
- Risks: If this value is edited without matching sibling/package fixtures, test expectations can become internally inconsistent.
- Study notes: Treat as opaque test data; meaning comes from cross-file correlation, not this file alone.

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu104/topology/core_siblings_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu104/topology/core_siblings_list)
- Purpose: Fixture for CPUs sharing the same core-sibling domain (typically same socket/cluster scope in Linux topology output).
- Important symbol/configuration: `80,88,96,104,112` (five related logical CPUs in this sibling set).
- Dependencies: Interpreted with `physical_package_id`, `thread_siblings_list`, and neighboring CPU fixture directories.
- Integration role: Validates sibling-list parsing and grouping behavior in libvirt topology handling.
- Risks: Cardinality/order mismatches versus other CPU entries can break topology graph assumptions in tests.
- Study notes: Compare this list against other `cpu*/topology/core_siblings_list` files to verify set symmetry.

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu104/topology/physical_package_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu104/topology/physical_package_id)
- Purpose: Fixture for package/socket membership of CPU 104.
- Important symbol/configuration: `16` (package ID).
- Dependencies: Must align with sibling lists and other CPUs in the same package across the fixture tree.
- Integration role: Supports tests that verify package-level aggregation and NUMA/socket mapping logic.
- Risks: Inconsistent package IDs can silently distort expected topology depth and grouping.
- Study notes: Useful anchor for checking whether `core_siblings_list` reflects same package-level grouping.

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu104/topology/thread_siblings_list](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu104/topology/thread_siblings_list)
- Purpose: Fixture for SMT thread siblings of CPU 104.
- Important symbol/configuration: `104` only (single-entry sibling list).
- Dependencies: Interacts with `core_id` and `core_siblings_list` to represent threading vs core/package structure.
- Integration role: Exercises code paths where a CPU appears single-threaded (or only one visible thread in fixture data).
- Risks: If other CPUs imply SMT pairing but this remains singleton, tests may represent mixed/edge topology; changes require careful global consistency checks.
- Study notes: This singleton is likely intentional edge coverage; verify expected behavior in tests around subcore/SMT handling.

