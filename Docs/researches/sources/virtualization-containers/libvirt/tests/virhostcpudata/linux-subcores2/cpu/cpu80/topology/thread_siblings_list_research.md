# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu80/topology/thread_siblings_list

Source group: `group-031586-6b2d35f6ea9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu80/topology/core_id`

- **Purpose**: Test fixture value representing Linux sysfs `core_id` for logical CPU `80` in libvirt host CPU topology tests.
- **Important symbol/config**: `2088` is the core identifier used to group CPUs that belong to the same physical core.
- **Dependencies**: Interpreted together with sibling files in the same `topology/` directory (`core_siblings_list`, `thread_siblings_list`, `physical_package_id`) and test parsers that mimic `/sys/devices/system/cpu/...`.
- **Integration role**: Helps libvirt validate host topology parsing and scheduling assumptions under the `linux-subcores2` scenario.
- **Risks**: If this ID is inconsistent with sibling lists, tests may pass/fail for the wrong reason (fixture coherence risk).
- **Study notes**: `core_id` uniqueness is typically package-local, not globally stable across systems; in fixtures, internal consistency matters more than real hardware realism.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu80/topology/core_siblings_list`

- **Purpose**: Encodes CPUs sharing the same core-sibling domain for CPU `80`.
- **Important symbol/config**: `80,88,96,104,112` defines the related logical CPUs in that sibling mask/list representation.
- **Dependencies**: Must align with fixture-wide CPU layout and parser expectations for Linux `core_siblings_list` formatting (comma-separated CPU list/ranges).
- **Integration role**: Used by libvirt tests to verify topology domain expansion and affinity-related logic at core/package scope.
- **Risks**: Non-matching sibling sets versus other CPUs’ reciprocal lists can break topology graph symmetry and reduce test trustworthiness.
- **Study notes**: Compare with nearby CPU fixture directories to confirm reciprocal membership (e.g., each listed CPU should typically include `80` in its own siblings list).

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu80/topology/physical_package_id`

- **Purpose**: Provides the socket/package identifier for logical CPU `80`.
- **Important symbol/config**: `16` indicates CPU `80` belongs to package/socket `16` in this synthetic topology.
- **Dependencies**: Coupled with package-level sibling expectations and any test logic grouping CPUs by `physical_package_id`.
- **Integration role**: Enables validation of multi-socket parsing and placement logic in virhostcpudata tests.
- **Risks**: Incorrect package mapping can hide bugs in NUMA/socket-aware logic or create false negatives in placement tests.
- **Study notes**: Ensure all CPUs in `core_siblings_list` are coherent with package `16` if the scenario intends same-package grouping.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-subcores2/cpu/cpu80/topology/thread_siblings_list`

- **Purpose**: Defines SMT thread siblings for CPU `80`.
- **Important symbol/config**: `80` alone implies no additional hardware thread sibling (effectively single-threaded core view for this logical CPU in fixture terms).
- **Dependencies**: Must be interpreted alongside `core_id` and `core_siblings_list`; parser behavior depends on Linux thread sibling list format.
- **Integration role**: Tests libvirt handling of thread topology, especially cases with SMT disabled/absent or intentionally modeled as single-thread entries.
- **Risks**: If scenario expects SMT but list is singleton, test intent may be ambiguous; could mask regressions in thread-pair handling.
- **Study notes**: This singleton value is often intentional in edge-case fixtures; verify against `linux-subcores2` scenario goals before assuming it is anomalous.

