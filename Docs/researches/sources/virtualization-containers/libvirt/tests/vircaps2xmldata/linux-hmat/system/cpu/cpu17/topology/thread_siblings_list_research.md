# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu17/topology/thread_siblings_list

Source group: `group-029954-19fc1fed916e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu17/topology/core_id`

- Purpose: Fixture value representing Linux sysfs `core_id` for logical CPU `cpu17` in a libvirt `vircaps2xml` test dataset.
- Important symbol/config: `0` (CPU 17 is mapped to core ID 0 within its package/die namespace).
- Dependencies: Consumed with neighboring topology files (`die_id`, `physical_package_id`, `thread_siblings_list`) by test parsers that emulate host CPU discovery.
- Integration role: Helps libvirt build deterministic CPU topology/capabilities XML for the `linux-hmat` test scenario.
- Risks: If inconsistent with sibling topology files, generated topology may be invalid or misleading in tests.
- Study notes: Validate this against other `cpu*/topology/core_id` entries to confirm expected core numbering pattern.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu17/topology/die_id`

- Purpose: Fixture value for sysfs `die_id` of logical CPU 17.
- Important symbol/config: `0` (CPU 17 belongs to die 0 within its package).
- Dependencies: Interpreted together with package/core/thread-sibling metadata during capabilities conversion.
- Integration role: Contributes die-level grouping in synthesized host topology for test XML output.
- Risks: Wrong die assignment can break NUMA/die topology expectations in regression tests.
- Study notes: Compare with all CPUs under package 17 to confirm die segmentation assumptions in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu17/topology/physical_package_id`

- Purpose: Fixture value for sysfs `physical_package_id` of logical CPU 17.
- Important symbol/config: `17` (CPU 17 is in socket/package 17 in this synthetic dataset).
- Dependencies: Cross-checked with other CPUs’ package IDs and HMAT/NUMA fixture structure.
- Integration role: Drives socket/package mapping in libvirt capabilities XML generation.
- Risks: Outlier package IDs can inflate socket count or create unrealistic topology if not intentional.
- Study notes: Inspect package ID distribution across `cpu*` to understand whether this test models one-thread-per-socket or another atypical topology.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu17/topology/thread_siblings_list`

- Purpose: Fixture value for sysfs `thread_siblings_list` of logical CPU 17.
- Important symbol/config: `17` (only itself listed; implies no SMT sibling for this logical CPU).
- Dependencies: Should align with sibling masks/lists (if present elsewhere) and core/thread assumptions in parser logic.
- Integration role: Defines SMT relationship used when libvirt infers threading topology.
- Risks: Mismatch with core/thread data can cause inconsistent thread topology in generated XML.
- Study notes: Check whether all CPUs in this fixture have singleton sibling lists, indicating SMT-disabled or 1-thread cores in the test model.

