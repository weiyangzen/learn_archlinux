# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/topology/thread_siblings_list

Source group: `group-030345-d117b4091da4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/topology/cluster_cpus`
- Purpose: Captures kernel-exported cluster CPU mask for logical CPU 46 in the test fixture.
- Important symbols/configuration: `00004000,00004000` (hex cpumask format).
- Dependencies: Linux `/sys/devices/system/cpu/cpu*/topology` mask encoding; paired with `cluster_cpus_list`.
- Integration role: Lets topology parsers validate/consume mask-form cluster membership.
- Risks: Bit-order/chunk-order misinterpretation can map wrong CPUs.
- Study notes: This mask aligns with CPUs `14,46` when decoded like the list file.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/topology/cluster_cpus_list`
- Purpose: Human-readable cluster membership list for CPU 46.
- Important symbols/configuration: `14,46`.
- Dependencies: Must be consistent with `cluster_cpus` mask.
- Integration role: Easier parsing/debug path versus hex mask in test expectations.
- Risks: Drift from mask file would create ambiguous topology truth.
- Study notes: Indicates a 2-CPU grouping for this cluster view.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/topology/cluster_id`
- Purpose: Records cluster identifier for CPU 46.
- Important symbols/configuration: `65535`.
- Dependencies: Architecture/kernel topology implementation for cluster IDs.
- Integration role: Exercising libvirt handling of high/sentinel-like cluster IDs in AMD fixture data.
- Risks: Consumers may incorrectly assume cluster IDs are small/contiguous.
- Study notes: Treat as fixture data to preserve, not normalize.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/topology/core_cpus`
- Purpose: Core-level cpumask for CPU 46.
- Important symbols/configuration: `00004000,00004000`.
- Dependencies: Kernel cpumask encoding; paired with `core_cpus_list`.
- Integration role: Drives SMT/core sibling interpretation in capability conversion tests.
- Risks: Wrong cpumask decoding breaks thread/core mapping.
- Study notes: Matches `14,46`, suggesting CPU 46 shares core with CPU 14.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/topology/core_cpus_list`
- Purpose: Readable core-level sibling list for CPU 46.
- Important symbols/configuration: `14,46`.
- Dependencies: Must match `core_cpus`.
- Integration role: Secondary representation used by parsers/tests for core membership.
- Risks: Inconsistency with mask representation may hide parser bugs.
- Study notes: Confirms a two-thread core view in fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/topology/core_id`
- Purpose: Core identifier for CPU 46.
- Important symbols/configuration: `10`.
- Dependencies: Kernel-assigned core numbering policy.
- Integration role: Used to populate per-CPU core index in generated capability XML.
- Risks: Assuming IDs are sequential/unique across dies can be wrong.
- Study notes: Must be interpreted alongside package/die context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/topology/core_siblings`
- Purpose: Package-level sibling mask (CPUs sharing package with CPU 46).
- Important symbols/configuration: `0000ffff,0000ffff`.
- Dependencies: Kernel topology export; paired with `core_siblings_list`.
- Integration role: Important for socket/package boundary modeling.
- Risks: Misread mask width can truncate sibling set.
- Study notes: Decodes to `0-15,32-47` per companion list.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/topology/core_siblings_list`
- Purpose: Readable package-level sibling list for CPU 46.
- Important symbols/configuration: `0-15,32-47`.
- Dependencies: Must align with `core_siblings` mask.
- Integration role: Provides explicit CPU span for package membership in tests.
- Risks: Parser assumptions about contiguous ranges may fail on other fixtures.
- Study notes: Shows non-single-block numbering (gap `16-31`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/topology/die_cpus`
- Purpose: Die-local cpumask for CPU 46.
- Important symbols/configuration: `0000f000,0000f000`.
- Dependencies: Kernel die topology support; paired with `die_cpus_list`.
- Integration role: Validates die-level partitioning in capability generation.
- Risks: Incorrect mask chunk interpretation changes die membership.
- Study notes: Companion list resolves it as `12-15,44-47`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/topology/die_cpus_list`
- Purpose: Readable die membership for CPU 46.
- Important symbols/configuration: `12-15,44-47`.
- Dependencies: Consistency with `die_cpus`.
- Integration role: Supports die-aware topology checks in tests.
- Risks: Hardcoded assumptions about die size can regress on new hardware shapes.
- Study notes: Indicates CPU 46 belongs to a 8-CPU die grouping (across two ranges).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/topology/die_id`
- Purpose: Die ID for CPU 46.
- Important symbols/configuration: `1`.
- Dependencies: Kernel/hardware die enumeration.
- Integration role: Key scalar for mapping CPU to die in XML topology.
- Risks: Treating die IDs as globally ordered can mislead cross-package logic.
- Study notes: Interpret jointly with `physical_package_id`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/topology/package_cpus`
- Purpose: Package cpumask for CPU 46.
- Important symbols/configuration: `0000ffff,0000ffff`.
- Dependencies: Kernel package topology export; paired with list file.
- Integration role: Establishes socket/package CPU extent in fixture.
- Risks: If parser conflates package and die masks, topology depth is lost.
- Study notes: Same mask as `core_siblings` here, consistent with sysfs convention.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/topology/package_cpus_list`
- Purpose: Readable package membership list for CPU 46.
- Important symbols/configuration: `0-15,32-47`.
- Dependencies: Must match `package_cpus`.
- Integration role: Test-friendly representation for socket-level assertions.
- Risks: Future fixture updates may alter ranges; brittle string comparisons can fail.
- Study notes: Same span as `core_siblings_list`, reinforcing package scope.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/topology/physical_package_id`
- Purpose: Physical package/socket ID for CPU 46.
- Important symbols/configuration: `0`.
- Dependencies: Kernel socket enumeration.
- Integration role: Used for socket grouping in capability output.
- Risks: Assuming single-socket globally from this one file would be overreach.
- Study notes: Only confirms CPU 46 is in package `0` in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/topology/ppin`
- Purpose: Exposes processor identifier value captured in fixture.
- Important symbols/configuration: `0x2b63d75919c4014`.
- Dependencies: Kernel/platform support for `ppin` export.
- Integration role: Preserves raw topology-adjacent identity data for realistic sysfs snapshot testing.
- Risks: Sensitive/hardware-unique style identifier; should remain test-fixture-only, not semantic key.
- Study notes: No derivation should depend on this unless explicitly required by parser logic.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/topology/thread_siblings`
- Purpose: Thread sibling cpumask for CPU 46.
- Important symbols/configuration: `00004000,00004000`.
- Dependencies: Kernel SMT sibling reporting; paired with list file.
- Integration role: Critical input for thread/core topology mapping in libvirt tests.
- Risks: Confusion between thread/core/package sibling files can produce wrong vCPU topology.
- Study notes: Mask maps to the same pair `14,46`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu46/topology/thread_siblings_list`
- Purpose: Readable SMT sibling list for CPU 46.
- Important symbols/configuration: `14,46`.
- Dependencies: Must match `thread_siblings` mask.
- Integration role: Directly communicates SMT pairing for assertions/debugging.
- Risks: Any mismatch with `core_cpus_list` would indicate inconsistent fixture capture.
- Study notes: In this snapshot, thread siblings and core CPUs are equivalent sets.

