# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu4/topology/thread_siblings_list

Source group: `group-031239-d1d01978ced6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu4/topology/core_id`

- **Purpose**: Test-fixture value mirroring Linux sysfs CPU topology for logical CPU `cpu4`; identifies which core this logical CPU belongs to.
- **Important symbols/config**: Raw scalar `4` (core identifier within the package/NUMA topology model exposed by kernel).
- **Dependencies**: Consumed by libvirt host CPU data parsing tests that read `.../topology/core_id` files in a sysfs-like tree.
- **Integration role**: Helps validate mapping from per-CPU topology files into libvirt’s internal CPU/core/thread model.
- **Risks**: If this value drifts from sibling files (`thread_siblings_list`, `core_siblings_list`), tests may become internally inconsistent and either fail or mask parser bugs.
- **Study notes**: `core_id` is a topology identity field, not a CPU index; compare with sibling lists to infer SMT vs non-SMT layout.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu4/topology/core_siblings_list`

- **Purpose**: Encodes all logical CPUs sharing the same physical package as `cpu4`.
- **Important symbols/config**: Range `0-7` indicates package-wide sibling set includes CPUs 0 through 7.
- **Dependencies**: Parsed alongside `physical_package_id` and other sibling masks/lists by test code emulating host topology discovery.
- **Integration role**: Verifies package-scope affinity/sibling parsing and normalization of Linux list syntax (`N-M` ranges).
- **Risks**: Range formatting is parser-sensitive; changes in expected syntax handling could break tests if list parsing assumptions are wrong.
- **Study notes**: Distinct from `thread_siblings_list`; this is socket/package scope, not per-core SMT scope.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu4/topology/physical_package_id`

- **Purpose**: Declares package/socket ID for `cpu4`.
- **Important symbols/config**: Scalar `0` (CPU belongs to physical package 0).
- **Dependencies**: Correlated with `core_siblings_list` and cross-CPU fixture files to build full package topology in tests.
- **Integration role**: Anchor value for grouping CPUs by socket during host capability construction in libvirt tests.
- **Risks**: Misalignment with package sibling ranges can cause false topology models and misleading regression results.
- **Study notes**: In single-socket fixtures this often stays `0`; multi-socket behavior must be validated using other CPU directories, not this file alone.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-rhelsa-3.19.0-mustang/cpu/cpu4/topology/thread_siblings_list`

- **Purpose**: Lists logical CPUs that are SMT siblings of `cpu4` within the same core.
- **Important symbols/config**: Scalar/list `4` only, implying no additional SMT thread sibling for this logical CPU in fixture data.
- **Dependencies**: Used with `core_id` to derive per-core threading width in parser tests.
- **Integration role**: Validates handling of single-entry sibling lists and non-hyperthreaded (or effectively single-thread-per-core) topology cases.
- **Risks**: Easy to misread as malformed if code assumes comma/range or >1 sibling for SMT-enabled systems.
- **Study notes**: Contrast with `core_siblings_list=0-7`: wide package membership but single-thread core membership for this CPU entry.

