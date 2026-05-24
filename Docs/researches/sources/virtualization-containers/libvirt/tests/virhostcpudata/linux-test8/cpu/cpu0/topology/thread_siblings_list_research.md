# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu0/topology/thread_siblings_list

Source group: `group-032029-254155569076`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu0/topology/core_id`

- **Purpose**: Fixture value for CPU topology tests, representing `cpu0`’s core index within a package (`core_id = 0`).
- **Important symbols/config**: Literal scalar `0` (no key/value format), matching Linux sysfs-style topology files.
- **Dependencies**: Consumed together with sibling topology fixtures (`physical_package_id`, `thread_siblings_list`, and likely other `cpu*/topology/*` files) by libvirt host CPU data parsing tests.
- **Integration role**: Helps validate libvirt’s interpretation of per-CPU core mapping in the `linux-test8` synthetic host snapshot.
- **Risks**: If this value is changed without updating related topology fixtures, tests may encode impossible or inconsistent CPU layouts.
- **Study notes**: Interpret as logical core identity, not CPU number; consistency with sibling-thread mapping is the key check.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu0/topology/physical_package_id`

- **Purpose**: Fixture for socket/package placement of `cpu0` (`physical_package_id = 0`).
- **Important symbols/config**: Literal `0`, indicating package/socket 0.
- **Dependencies**: Semantically tied to all other CPU entries in the same test tree; package IDs across CPUs define socket topology.
- **Integration role**: Supports test coverage for libvirt logic that groups cores/threads by physical package.
- **Risks**: Inconsistent package IDs across related fixture files can cause misleading failures or mask parser bugs.
- **Study notes**: Package ID defines socket grouping; verify against other CPUs in `linux-test8` when reasoning about NUMA/socket expectations.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu0/topology/thread_siblings_list`

- **Purpose**: Fixture listing SMT siblings for `cpu0` (`0,4`), indicating two hardware threads on one core.
- **Important symbols/config**: CSV/range-list syntax used by Linux sysfs cpulists; here it is an explicit pair.
- **Dependencies**: Must align with `core_id` and corresponding `cpu4` topology files (reciprocal sibling relation expected).
- **Integration role**: Validates libvirt parsing of thread sibling masks/lists and hyperthreading topology reconstruction.
- **Risks**: Non-reciprocal or mismatched sibling lists across CPUs can create invalid topology and brittle test behavior.
- **Study notes**: `0,4` implies `cpu0` and `cpu4` share a core; check reciprocity and core/package consistency when debugging topology tests.

