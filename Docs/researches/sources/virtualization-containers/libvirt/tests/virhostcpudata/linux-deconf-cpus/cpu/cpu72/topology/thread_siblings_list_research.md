# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu72/topology/thread_siblings_list

Source group: `group-031120-74e99b1e4adc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu72/topology/core_id`

- **Purpose**: Records Linux sysfs topology value for logical CPU `72`’s `core_id`.
- **Important symbol/config**: Value is `232` (core identifier within host topology namespace).
- **Dependencies**: Interpreted together with `physical_package_id`, `core_siblings_list`, and `thread_siblings_list` under the same `cpu72/topology` fixture.
- **Integration role**: Part of libvirt test host-CPU snapshot data (`virhostcpudata`) used to validate topology parsing/normalization logic.
- **Risks**: If `core_id` is inconsistent with sibling/package files, tests may either fail noisily or encode invalid topology assumptions.
- **Study notes**: `core_id` is not necessarily contiguous or small; large values like `232` are plausible in firmware/kernel enumerations.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu72/topology/core_siblings_list`

- **Purpose**: Captures CPUs sharing the same physical package/die-level sibling mask for CPU `72`.
- **Important symbol/config**: Value `40,48,72` indicates three logical CPUs in the same core-sibling set.
- **Dependencies**: Must align with `physical_package_id=1`; cross-checked against per-CPU topology entries for CPUs `40` and `48` in the same dataset.
- **Integration role**: Enables tests to verify libvirt handling of cpumask list parsing and NUMA/package relationship inference.
- **Risks**: Mismatched masks across CPUs can create asymmetric topology that may expose parser edge cases or invalidate expected fixtures.
- **Study notes**: This is a list-format cpumask (not hex mask); parser behavior for ordering and delimiters is important.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu72/topology/physical_package_id`

- **Purpose**: Declares socket/package assignment for logical CPU `72`.
- **Important symbol/config**: Value is `1` (CPU 72 belongs to package/socket 1).
- **Dependencies**: Should be consistent with other CPUs in `core_siblings_list` and broader package grouping in the fixture.
- **Integration role**: Used by host CPU topology tests to validate package-level grouping and exposure in libvirt capabilities data.
- **Risks**: Incorrect package IDs can silently skew topology-derived scheduling or pinning expectations in tests.
- **Study notes**: Package IDs are kernel-exposed identifiers and can be non-zero-based depending on platform/configuration.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-deconf-cpus/cpu/cpu72/topology/thread_siblings_list`

- **Purpose**: Captures SMT/thread-level siblings for logical CPU `72`.
- **Important symbol/config**: Value `72` means no additional hyperthread sibling is present/enabled for this logical CPU in fixture data.
- **Dependencies**: Interacts with `core_id` and `core_siblings_list`; a singleton thread sibling list suggests SMT-off or single-thread core representation.
- **Integration role**: Supports tests around thread topology parsing and edge cases where thread sibling set size is 1.
- **Risks**: If other topology files imply SMT pairs but this file is singleton, fixture inconsistency could produce ambiguous failures.
- **Study notes**: Singleton `thread_siblings_list` is a useful deconfigured-CPU scenario for validating robust handling of partial/altered host topology.

