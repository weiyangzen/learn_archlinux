# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu11/topology/thread_siblings_list

Source group: `group-032184-a3817d058ab6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu11/topology/core_cpus`
- Purpose: Sysfs fixture for CPU11’s per-core cpumask in hex form.
- Important symbols/configuration: Value `800` (bit 11 set only).
- Dependencies: Kernel-style cpumask encoding; paired with `core_cpus_list`.
- Integration role: Not directly read by current libvirt host CPU parsing path; kept for realistic `/sys` topology fixture completeness.
- Risks: Mask/list mismatch would make fixture internally inconsistent and could break future parser/tests that start consuming this field.
- Study notes: `800` aligns with `core_cpus_list=11` and `thread_siblings=800`, consistent with 1 thread/core in this dataset.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu11/topology/core_cpus_list`
- Purpose: Human-readable list form of CPU11’s core cpumask.
- Important symbols/configuration: Value `11`.
- Dependencies: Companion to `core_cpus`.
- Integration role: Fixture fidelity field; not directly consumed by `virHostCPUGet*` code path.
- Risks: Divergence from `core_cpus` introduces contradictory topology metadata.
- Study notes: Single-entry list confirms no SMT sibling for this core in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu11/topology/core_id`
- Purpose: Core index within the socket/die topology.
- Important symbols/configuration: Value `1`.
- Dependencies: Read by `virHostCPUGetCore()` in `src/util/virhostcpu.c`.
- Integration role: Feeds per-CPU capability population (`virCapabilitiesFillCPUInfo`).
- Risks: Wrong core ID skews topology grouping in generated host capabilities.
- Study notes: Matches neighbor pattern (`cpu10 core_id=0`, `cpu11 core_id=1`) inside die 2.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu11/topology/core_siblings`
- Purpose: Socket-level sibling cpumask for CPU11’s core group in hex.
- Important symbols/configuration: Value `fc0` (bits 6-11 set).
- Dependencies: Companion to `core_siblings_list`.
- Integration role: Not directly parsed by current libvirt host CPU code path.
- Risks: If consumed later, malformed mask would corrupt core-sibling interpretation.
- Study notes: Equal to `package_cpus`, reflecting this fixture’s layout where socket CPUs are `6-11`.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu11/topology/core_siblings_list`
- Purpose: List-form representation of `core_siblings`.
- Important symbols/configuration: Value `6-11`.
- Dependencies: Companion of `core_siblings`.
- Integration role: Fixture realism; not currently read by libvirt host CPU parser.
- Risks: Range drift versus mask would create ambiguity in expected topology.
- Study notes: Consistent with `physical_package_id=1` in this per-CPU subtree.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu11/topology/die_cpus`
- Purpose: Die-local cpumask for CPU11 in hex.
- Important symbols/configuration: Value `c00` (bits 10-11 set).
- Dependencies: Companion to `die_cpus_list`.
- Integration role: Not currently parsed by `virHostCPUGetDie()` (which reads only `die_id`), but useful as complete sysfs snapshot data.
- Risks: Incorrect die mask would conflict with `die_id` expectations for cross-validation tooling.
- Study notes: Matches sibling CPU10 in same die (`10-11`).

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu11/topology/die_cpus_list`
- Purpose: List-form CPUs belonging to CPU11’s die.
- Important symbols/configuration: Value `10-11`.
- Dependencies: Mirrors `die_cpus`.
- Integration role: Fixture-only context (not directly consumed in parser path).
- Risks: List/mask inconsistency can hide fixture quality issues.
- Study notes: Aligns with `die_id=2`; other sampled dies in this socket use two-CPU ranges.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu11/topology/die_id`
- Purpose: Numeric die identifier for CPU11.
- Important symbols/configuration: Value `2`.
- Dependencies: Read by `virHostCPUGetDie()`; missing/-1 is normalized to 0 by parser logic.
- Integration role: Included in host capabilities CPU records (`die_id` attribute).
- Risks: Bad die ID collapses or mis-partitions topology in capabilities output/tests.
- Study notes: Critical for this `with-die` fixture since the scenario explicitly exercises die-aware topology.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu11/topology/package_cpus`
- Purpose: Socket/package cpumask in hex for CPU11.
- Important symbols/configuration: Value `fc0`.
- Dependencies: Companion to `package_cpus_list`.
- Integration role: Not directly used by `virHostCPUGetSocket()` (which reads `physical_package_id`), but part of realistic sysfs tree.
- Risks: If future logic consumes it, bad value would affect socket membership.
- Study notes: Same mask as `core_siblings` here, indicating all package CPUs are `6-11`.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu11/topology/package_cpus_list`
- Purpose: List-form socket membership for CPU11.
- Important symbols/configuration: Value `6-11`.
- Dependencies: Companion of `package_cpus`.
- Integration role: Fixture completeness only in current code path.
- Risks: Contradictions with `physical_package_id` and `package_cpus` reduce test trustworthiness.
- Study notes: Supports one-socket aggregate seen in expected output (`Sockets: 1`).

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu11/topology/physical_package_id`
- Purpose: Numeric socket/package ID for CPU11.
- Important symbols/configuration: Value `1`.
- Dependencies: Read by `virHostCPUGetSocket()`; missing/-1 normalized to 0.
- Integration role: Drives socket_id assignment in capabilities CPU topology.
- Risks: Wrong package ID misplaces CPU across sockets.
- Study notes: In this fixture, CPUs `6-11` share package `1` (other package is `0`).

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu11/topology/thread_siblings`
- Purpose: Hex cpumask of thread siblings for CPU11.
- Important symbols/configuration: Value `800`.
- Dependencies: Pair for `thread_siblings_list` representation.
- Integration role: Current parser reads `thread_siblings_list` (not this hex file) via `virHostCPUGetSiblingsList()`.
- Risks: If list and mask diverge, fixture may hide topology encoding bugs.
- Study notes: Single-bit mask confirms 1 thread per core in this synthetic environment.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-with-die/cpu/cpu11/topology/thread_siblings_list`
- Purpose: List-form thread sibling data for CPU11.
- Important symbols/configuration: Value `11`.
- Dependencies: Read by `virHostCPUGetSiblingsList()` in `src/util/virhostcpu.c`.
- Integration role: Directly affects sibling bitmap, which contributes to thread count and CPU topology in capabilities.
- Risks: Parse failure or malformed list can break host CPU capability detection for this test.
- Study notes: This is the key sibling file actually consumed in current path; consistent with expected fixture summary (`Threads: 1`).

