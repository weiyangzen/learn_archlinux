# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu4/topology/thread_siblings_list

Source group: `group-030936-80efb6aecb85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu4/topology/core_id`

- **Purpose**: Test fixture for Linux CPU topology, giving logical CPU `cpu4` a `core_id` of `4`.
- **Important symbols/config**: Raw scalar value `4` (no key/value syntax); interpreted by libvirt test parsers as sysfs `core_id`.
- **Dependencies**: Consumed together with sibling/package topology files under the same `cpu4/topology/` directory.
- **Integration role**: Helps `vircaps2xml` topology synthesis map CPU-to-core relationships when generating capabilities XML in `linux-resctrl` test scenarios.
- **Risks**: If inconsistent with sibling lists, tests may model impossible CPU topology and hide parser bugs or create brittle expectations.
- **Study notes**: `core_id` is per-package/core numbering from sysfs; by itself it does not encode SMT/thread count.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu4/topology/core_siblings_list`

- **Purpose**: Defines CPUs sharing the same physical package as `cpu4`.
- **Important symbols/config**: Value `0-5`, a cpulist range format used by Linux sysfs.
- **Dependencies**: Must align with `physical_package_id` and other CPUs’ `core_siblings_list` for package-level consistency.
- **Integration role**: Used by topology detection to infer socket/package membership and package CPU span in generated capabilities.
- **Risks**: Range parsing edge cases (`0-5` syntax) are critical; mismatches across fixture files can cause incorrect socket counts.
- **Study notes**: In Linux, `core_siblings_list` usually means all logical CPUs in one socket/package, not just same core.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu4/topology/physical_package_id`

- **Purpose**: Assigns `cpu4` to physical package/socket `0`.
- **Important symbols/config**: Scalar integer `0`.
- **Dependencies**: Should be coherent with `core_siblings_list=0-5` (implying CPUs 0..5 are package 0).
- **Integration role**: Socket identity input for capability XML generation and package topology validation in tests.
- **Risks**: If package IDs drift from sibling lists, tests may pass/fail for the wrong reasons depending on parser precedence.
- **Study notes**: Package IDs are local identifiers (not guaranteed globally stable outside one system snapshot), appropriate for fixture-based tests.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu4/topology/thread_siblings_list`

- **Purpose**: Indicates SMT/thread siblings for `cpu4`.
- **Important symbols/config**: Value `4`, meaning only itself is listed.
- **Dependencies**: Must remain consistent with `core_id=4`; suggests no hyperthread pair for this core in fixture data.
- **Integration role**: Drives libvirt’s interpretation of thread topology (threads-per-core) in capabilities output.
- **Risks**: If other CPUs imply SMT but this file is singleton, resulting topology may appear asymmetric; good for edge-case testing but risky if unintended.
- **Study notes**: Singleton `thread_siblings_list` typically models SMT disabled/absent for that core (or globally 1 thread per core in this fixture).

