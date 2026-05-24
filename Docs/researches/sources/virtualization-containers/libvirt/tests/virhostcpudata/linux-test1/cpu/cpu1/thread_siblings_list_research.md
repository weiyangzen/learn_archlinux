# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test1/cpu/cpu1/thread_siblings_list

Source group: `group-031804-29e06aa12e11`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test1/cpu/cpu1/core_id`

- **Purpose**: Test fixture value for CPU1’s core identifier (`1`) in a Linux-like CPU topology snapshot.
- **Important symbols/config**: Single scalar `core_id=1`; implies CPU1 is modeled as belonging to core index 1.
- **Dependencies**: Consumed by libvirt host CPU data parsing logic that reads sysfs-style topology files.
- **Integration role**: Helps validate that topology reconstruction distinguishes per-CPU core IDs correctly.
- **Risks**: If paired files (siblings/package IDs) are inconsistent, tests may pass/fail for the wrong reason.
- **Study notes**: Compare against `thread_siblings_list` and `core_siblings_list` to confirm whether this fixture encodes SMT or single-thread cores.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test1/cpu/cpu1/core_siblings_list`

- **Purpose**: Encodes CPUs sharing the same physical package as CPU1; value `0-1`.
- **Important symbols/config**: Range syntax `0-1` (Linux cpulist format) indicates CPUs 0 and 1 are in the same package/domain.
- **Dependencies**: Requires parser support for cpulist/range notation, not just single integers.
- **Integration role**: Validates socket/package-level affinity/topology interpretation in host CPU discovery tests.
- **Risks**: Misparsing ranges can collapse topology and break NUMA/package-aware behavior.
- **Study notes**: Cross-check with `physical_package_id=0`; both should align to one package containing CPUs 0 and 1.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test1/cpu/cpu1/online`

- **Purpose**: Marks CPU1 online state; value `1` means enabled/present for scheduling.
- **Important symbols/config**: Boolean-like sysfs convention (`1` online, `0` offline).
- **Dependencies**: Read by host CPU enumeration logic that may skip offline CPUs.
- **Integration role**: Ensures test topology includes CPU1 as active when building host capability data.
- **Risks**: If expected CPU count assumes online CPUs only, wrong value can mask/offload topology bugs.
- **Study notes**: Verify consistency with fixture-wide CPU set; online flags should match expected active map.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test1/cpu/cpu1/physical_package_id`

- **Purpose**: Defines package/socket ID for CPU1; value `0`.
- **Important symbols/config**: Scalar package index; aligns CPU1 to package 0.
- **Dependencies**: Used together with sibling lists to derive socket/package grouping.
- **Integration role**: Supports tests of host socket topology and capability reporting.
- **Risks**: Divergence from `core_siblings_list` can create contradictory topology in fixture data.
- **Study notes**: Confirm all CPUs listed in CPU1’s core siblings also report package ID 0 in their respective files.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test1/cpu/cpu1/thread_siblings_list`

- **Purpose**: Provides thread-level sibling set for CPU1; value `1`.
- **Important symbols/config**: Single CPU entry indicates no sibling thread listed for CPU1 in this fixture view.
- **Dependencies**: Parser must handle cpulist format even when it degenerates to one element.
- **Integration role**: Influences whether libvirt interprets CPU1 as SMT-paired or effectively single-thread in this topology sample.
- **Risks**: Potential semantic mismatch with `core_siblings_list=0-1` if test intends SMT pairing but omits CPU0 from thread siblings.
- **Study notes**: This is a key consistency checkpoint; inspect companion `cpu0/thread_siblings_list` in the same fixture to determine intended topology model.

