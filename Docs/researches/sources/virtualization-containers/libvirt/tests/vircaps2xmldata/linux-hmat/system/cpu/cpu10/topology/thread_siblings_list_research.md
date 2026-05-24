# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu10/topology/thread_siblings_list

Source group: `group-029919-c07550419186`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu10/topology/core_id`

- **Purpose**: Fixture value for Linux sysfs CPU topology in a libvirt `vircaps2xml` test dataset (`linux-hmat` scenario).
- **Important symbol/config**: `core_id = 0`.
- **Dependencies**: Consumed by test code that reads mock sysfs topology files under `.../system/cpu/...` to build host capabilities XML.
- **Integration role**: Identifies CPU10’s core index within its package/die context; contributes to expected socket/core/thread mapping in generated capabilities.
- **Risks**: If inconsistent with sibling/package/die files, topology inference in tests may become invalid or produce misleading regressions.
- **Study notes**: Compare with neighboring CPU fixture directories to confirm whether `core_id` repeats across CPUs as intended for this HMAT topology model.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu10/topology/die_id`

- **Purpose**: Test fixture for CPU die placement in mock sysfs topology.
- **Important symbol/config**: `die_id = 0`.
- **Dependencies**: Parsed alongside `physical_package_id`, `core_id`, and sibling lists during capability extraction tests.
- **Integration role**: Indicates CPU10 belongs to die 0 within its physical package for this synthetic environment.
- **Risks**: Die/package mismatch across fixture files can break assumptions in NUMA/HMAT-aware capability interpretation.
- **Study notes**: Validate die uniformity rules in this dataset (single-die vs multi-die package expectations).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu10/topology/physical_package_id`

- **Purpose**: Fixture for socket/package identity of CPU10.
- **Important symbol/config**: `physical_package_id = 10`.
- **Dependencies**: Used with other topology files to reconstruct CPU hierarchy during test parsing.
- **Integration role**: Places CPU10 in package/socket 10; this is a key discriminator for cross-socket topology in expected XML output.
- **Risks**: High package id with minimal sibling list may represent a sparse synthetic topology; accidental edits could silently alter socket-count semantics in tests.
- **Study notes**: Cross-check package IDs across CPUs to understand whether this scenario models one CPU per package or a distributed multi-socket layout.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu10/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT/thread sibling relationship of CPU10.
- **Important symbol/config**: `thread_siblings_list = 10`.
- **Dependencies**: Interpreted with core/package data to infer SMT width and sibling masks/lists in capabilities generation logic.
- **Integration role**: Singleton list implies CPU10 has no sibling hyperthread in this test topology (SMT effectively 1 for this logical CPU).
- **Risks**: If other topology files imply multi-threaded cores, this singleton list would conflict and could invalidate expected topology behavior.
- **Study notes**: Compare with `thread_siblings` (if present elsewhere) and with other CPUs’ sibling lists to confirm intended SMT modeling.

