# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu159/topology/thread_siblings_list

Source group: `group-031694-a358c10fa061`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu159/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology (`core_id`) for logical CPU `159`.
- **Observed value**: `2288`.
- **Important symbols/config**: `core_id` is the kernel-exported identifier used to group threads belonging to the same physical core (within package/topology semantics).
- **Dependencies**: Interpreted together with `thread_siblings_list`, `core_siblings_list`, and `physical_package_id` for consistency checks.
- **Integration role**: Feeds libvirt host CPU topology parsing tests (`virhostcpudata`), especially subcore/topology handling.
- **Risks**: Large/non-sequential IDs can expose assumptions in code that expects dense or small core IDs.
- **Study notes**: Validate parser treats `core_id` as an opaque integer key, not an index.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu159/topology/core_siblings_list`

- **Purpose**: Fixture cpulist representing CPUs in the same physical package scope as CPU `159`.
- **Observed value**: `128,136,152-159`.
- **Important symbols/config**: Linux cpulist syntax (singletons + ranges).
- **Dependencies**: Must align with `physical_package_id=17`; should be a superset of `thread_siblings_list`.
- **Integration role**: Exercises list parsing and socket/package-level sibling grouping in libvirt tests.
- **Risks**: Non-contiguous list may break simplistic range-only parsers or assumptions of uniform adjacency.
- **Study notes**: Good case for testing cpulist tokenizer/normalizer behavior with mixed discrete and range entries.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu159/topology/physical_package_id`

- **Purpose**: Fixture socket/package identifier for CPU `159`.
- **Observed value**: `17`.
- **Important symbols/config**: `physical_package_id` ties per-CPU entries to a package-level topology domain.
- **Dependencies**: Should be consistent with all CPUs referenced by `core_siblings_list`.
- **Integration role**: Used by topology reconstruction logic to form NUMA/package groupings in host CPU data tests.
- **Risks**: If test code conflates package ID ordering with CPU numbering, sparse/high package IDs can reveal bugs.
- **Study notes**: Treat as label-like ID; avoid assumptions that package IDs start at 0 or are contiguous.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu159/topology/thread_siblings_list`

- **Purpose**: Fixture cpulist for SMT/thread siblings of CPU `159` (same core-level thread group).
- **Observed value**: `152-159`.
- **Important symbols/config**: Linux cpulist range format; implies an 8-CPU sibling set in this fixture.
- **Dependencies**: Should correlate with `core_id=2288` and be contained within `core_siblings_list`.
- **Integration role**: Validates libvirt’s interpretation of thread-level topology under subcore scenarios.
- **Risks**: Implementations assuming 2-way SMT may mis-handle wider sibling groups like `152-159`.
- **Study notes**: Useful stress case for generic SMT-width handling and inclusive range parsing.

