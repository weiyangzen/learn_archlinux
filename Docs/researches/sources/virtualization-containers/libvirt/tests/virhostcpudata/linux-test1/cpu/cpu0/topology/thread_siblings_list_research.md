# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test1/cpu/cpu0/topology/thread_siblings_list

Source group: `group-031803-d7b66e7d5732`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test1/cpu/cpu0/topology/core_id`

- **Purpose**: Test fixture value mirroring Linux sysfs CPU topology for `cpu0`; identifies the core index within a socket/package.
- **Important value**: `0` (CPU0 belongs to core ID 0).
- **Dependencies**: Consumed by libvirt test logic that parses `/sys/devices/system/cpu/.../topology/*`-style data.
- **Integration role**: Helps validate host CPU topology detection/mapping in `virhostcpudata` tests.
- **Risks**: If other topology fixture files are inconsistent with this value, tests may fail for reasons unrelated to parser logic.
- **Study notes**: Compare with `thread_siblings_list` and `core_siblings_list` to confirm whether fixture models SMT or single-thread-per-core behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test1/cpu/cpu0/topology/core_siblings_list`

- **Purpose**: Encodes CPUs sharing the same physical package (socket) as CPU0.
- **Important value**: `0-1` (socket includes logical CPUs 0 and 1).
- **Dependencies**: Parsed using CPU list/range parsing logic in libvirt host CPU topology handling.
- **Integration role**: Validates package-level sibling interpretation and cpumap expansion from range syntax.
- **Risks**: Range parsing edge cases (`0-1`, commas, sparse sets) are common failure points; malformed expectations can mask parser bugs.
- **Study notes**: Cross-check with `physical_package_id=0` and sibling files for CPU1 in same fixture set to verify symmetry.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test1/cpu/cpu0/topology/physical_package_id`

- **Purpose**: Declares socket/package ID for CPU0 in fixture.
- **Important value**: `0` (CPU0 is in package 0).
- **Dependencies**: Used alongside `core_siblings_list` to build package topology graph.
- **Integration role**: Supports tests that group logical CPUs by package for scheduling/pinning/topology reporting.
- **Risks**: Package IDs are topology-critical; mismatch with sibling lists creates contradictory fixture state.
- **Study notes**: Validate consistency across all `cpu*/topology/physical_package_id` files in `linux-test1`.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test1/cpu/cpu0/topology/thread_siblings_list`

- **Purpose**: Lists logical CPUs that are hardware threads of the same core as CPU0.
- **Important value**: `0` (only CPU0 is listed as same-core thread sibling).
- **Dependencies**: Parsed by same cpulist parser used for sibling masks/ranges.
- **Integration role**: Defines core-thread relationship for test scenario; indicates no SMT sibling for CPU0 in this fixture view.
- **Risks**: Potential ambiguity if other files imply 2-way SMT (e.g., package has CPUs 0-1 but thread siblings only `0`); may be intentional or a source of fragile assumptions.
- **Study notes**: Check CPU1’s `thread_siblings_list` and `core_id` to determine whether fixture represents two single-thread cores or asymmetric synthetic data.

