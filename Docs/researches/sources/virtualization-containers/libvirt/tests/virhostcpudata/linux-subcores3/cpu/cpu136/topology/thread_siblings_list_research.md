# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu136/topology/thread_siblings_list

Source group: `group-031661-d408e875f03f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu136/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology (`core_id`) for logical CPU `136` in libvirt host CPU data tests.
- **Important symbol/config**: `2272` (kernel-exposed core identifier, not necessarily contiguous/small).
- **Dependencies**: Linux sysfs topology semantics; libvirt test code that reads/parses `topology/core_id`.
- **Integration role**: Contributes to validating libvirt’s host topology discovery and grouping logic under the `linux-subcores3` scenario.
- **Risks**: Tests may accidentally assume compact/low core IDs; large numeric IDs can expose integer/format assumptions.
- **Study notes**: `core_id` is per-core identity within package context and should be interpreted alongside package/thread sibling files.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu136/topology/core_siblings_list`

- **Purpose**: Fixture for CPUs sharing the same physical core-sibling domain as CPU `136`.
- **Important symbol/config**: `128,136,152-159` (comma-separated list with range syntax).
- **Dependencies**: Linux list/range encoding format in sysfs; parser support in libvirt tests for mixed singletons + ranges.
- **Integration role**: Exercises topology mask/list parsing and sibling-domain modeling for scheduling/placement logic verification.
- **Risks**: Off-by-one/range parsing bugs; assumptions that siblings are contiguous or sorted in a simple pattern.
- **Study notes**: This value is structurally richer than scalar files and is useful for parser edge-case coverage.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu136/topology/physical_package_id`

- **Purpose**: Fixture for socket/package membership of CPU `136`.
- **Important symbol/config**: `17` (physical package/socket ID).
- **Dependencies**: Linux `physical_package_id` conventions; libvirt code combining package/core/thread data.
- **Integration role**: Enables multi-socket topology reconstruction in tests, particularly package-level grouping.
- **Risks**: Incorrect assumptions that package IDs start at `0` or are dense; cross-file inconsistency can invalidate fixture meaning.
- **Study notes**: Must be interpreted with `core_id` and sibling lists to derive full hierarchy.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores3/cpu/cpu136/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT thread siblings of logical CPU `136`.
- **Important symbol/config**: `136` (singleton list: no sibling thread exposed for this CPU in this dataset).
- **Dependencies**: Linux thread sibling list format; libvirt parser handling singleton vs multi-thread entries.
- **Integration role**: Verifies behavior when SMT is effectively absent/disabled (or represented as single-thread core) for this CPU.
- **Risks**: Code may assume at least two thread siblings on some architectures; singleton handling must remain correct.
- **Study notes**: Contrast with broader `core_siblings_list`; thread-level and core/package-level sibling domains are distinct.

