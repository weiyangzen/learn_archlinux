# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test5/cpu/cpu3/topology/thread_siblings_list

Source group: `group-031961-178613d45bbd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test5/cpu/cpu3/topology/core_id`

- **Purpose**: Fixture value emulating Linux sysfs `core_id` for logical CPU `cpu3` in libvirt host CPU data tests.
- **Important symbol/config**: Value is `3`, indicating this logical CPU maps to core ID 3 (within its package/NUMA context as interpreted by parser).
- **Dependencies**: Consumed by libvirt test code that reads `/cpu/*/topology/core_id` and builds host topology structures.
- **Integration role**: Helps validate that libvirt correctly parses per-CPU core identifiers and associates them with socket/package/thread data from sibling files.
- **Risks**: If inconsistent with sibling/package fixtures, tests may pass/fail for the wrong reason (topology mismatch vs parser bug).
- **Study notes**: Compare against `physical_package_id`, `core_siblings_list`, and other CPUs’ `core_id` values to confirm intended SMT/non-SMT model.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test5/cpu/cpu3/topology/core_siblings_list`

- **Purpose**: Fixture for Linux sysfs `core_siblings_list`, defining CPUs sharing the same physical package as `cpu3`.
- **Important symbol/config**: Value `0-3` means CPUs 0 through 3 are package siblings.
- **Dependencies**: Parsed alongside package/core/thread fields by libvirt’s host CPU topology discovery logic.
- **Integration role**: Establishes socket-level CPU mask for this test dataset; used to validate sibling mask parsing and package grouping.
- **Risks**: Mask syntax parsing (`range` format) is a common edge area; malformed or inconsistent masks can hide parser regressions.
- **Study notes**: Confirm reciprocal consistency: CPUs listed here should report matching package ID and compatible sibling lists in their own topology fixtures.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test5/cpu/cpu3/topology/physical_package_id`

- **Purpose**: Fixture value for sysfs `physical_package_id` of `cpu3`.
- **Important symbol/config**: Value `0`, placing `cpu3` in socket/package 0.
- **Dependencies**: Used with sibling masks and core/thread IDs during topology assembly in tests.
- **Integration role**: Anchors CPU-to-socket mapping; should align with `core_siblings_list` (`0-3`) for package-level correctness.
- **Risks**: Cross-file inconsistency (e.g., differing package IDs among `0-3`) can invalidate topology assumptions and produce misleading failures.
- **Study notes**: Track whether test scenario is single-socket multi-core; this value strongly suggests that pattern.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test5/cpu/cpu3/topology/thread_siblings_list`

- **Purpose**: Fixture for sysfs `thread_siblings_list`, representing SMT siblings for `cpu3`.
- **Important symbol/config**: Value `3` indicates no additional hardware thread sibling is exposed for this CPU (single-threaded core view in fixture).
- **Dependencies**: Parsed by libvirt’s topology code handling SMT/thread relationships.
- **Integration role**: Defines thread-level granularity for CPU 3; complements `core_id=3` and supports validation of non-SMT (or SMT-disabled) interpretation.
- **Risks**: If other CPUs imply SMT while this does not, parser behavior under mixed topology must be explicit; otherwise tests may be ambiguous.
- **Study notes**: Check other `cpu*/topology/thread_siblings_list` entries to confirm whether the entire fixture models 1 thread/core consistently.

