# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/topology/thread_siblings_list

Source group: `group-030673-0f1ba7b0ec97`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/topology/cluster_cpus`
- Purpose: Fixture value for CPU27’s `cluster_cpus` sysfs topology entry in a libvirt capability-conversion test dataset.
- Important symbols/config: `0000,08000008` is a hexadecimal CPU mask (kernel cpumask text form), indicating CPUs in CPU27’s cluster.
- Dependencies: Consumed together with `cluster_cpus_list`; parser must support comma-separated 32-bit mask chunks.
- Integration role: Helps vircaps/host-topology parsing logic validate mask-based cluster membership.
- Risks: Mask/list mismatch would make tests flaky or misleading; endianness/bit-order assumptions can be misread.
- Study notes: Cross-check with `cluster_cpus_list` (`3,27`) to confirm bit positions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/topology/cluster_cpus_list`
- Purpose: Human-readable CPU list companion to `cluster_cpus` for CPU27.
- Important symbols/config: `3,27` means cluster membership includes logical CPUs 3 and 27.
- Dependencies: Paired with `cluster_cpus`; depends on kernel-style list formatting.
- Integration role: Verifies list-format parsing and consistency against mask-format parsing.
- Risks: If parser normalizes ranges differently, string-level comparisons can fail.
- Study notes: This implies a 2-thread/paired topology view for this cluster entry.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/topology/cluster_id`
- Purpose: Fixture for CPU27’s cluster identifier.
- Important symbols/config: `150` is the cluster ID value.
- Dependencies: Interpreted with other topology IDs (`core_id`, `die_id`, package ID).
- Integration role: Supports validation that IDs are ingested and mapped into libvirt’s internal topology model.
- Risks: ID semantics are architecture/kernel-dependent; tests must treat as opaque numeric identity.
- Study notes: Distinct from `core_id=11`, showing cluster and core are different grouping axes.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/topology/core_cpus`
- Purpose: Fixture for CPUs sharing CPU27’s core (mask form).
- Important symbols/config: `0000,08000008` cpumask.
- Dependencies: Must align with `core_cpus_list`.
- Integration role: Exercises core-level sibling detection in mask form.
- Risks: Duplicate meaning with thread siblings can hide parser bugs if not independently validated.
- Study notes: Same value as `thread_siblings` here, suggesting SMT pairing maps directly to core sharing.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/topology/core_cpus_list`
- Purpose: List-form core-sharing CPUs for CPU27.
- Important symbols/config: `3,27`.
- Dependencies: Companion to `core_cpus`.
- Integration role: Confirms parser can read and preserve explicit CPU lists.
- Risks: Off-by-one CPU index interpretation would corrupt topology.
- Study notes: Matches cluster/thread lists in this fixture, indicating a consistent two-CPU sibling set.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/topology/core_id`
- Purpose: Fixture core identifier for CPU27.
- Important symbols/config: `11`.
- Dependencies: Used with sibling sets (`core_cpus*`, `thread_siblings*`).
- Integration role: Key for grouping logical CPUs into cores in capability XML generation.
- Risks: Reused IDs across packages/dies require scoping; parser must not assume global uniqueness.
- Study notes: Compare against other CPUs in dataset to verify ID-sharing behavior.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/topology/core_siblings`
- Purpose: Mask-form set of CPUs that share package-level sibling domain with CPU27.
- Important symbols/config: `aaaa,aaaaaaaa` (broad cpumask pattern).
- Dependencies: Paired with `core_siblings_list`; requires cpumask parser.
- Integration role: Tests larger sibling-domain parsing beyond a single core pair.
- Risks: Hex pattern is dense and easy to misread manually; parser bugs may pass without list cross-checks.
- Study notes: Corresponding list includes all odd CPUs 1..47, indicating one package-side subset.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/topology/core_siblings_list`
- Purpose: List-form package/core-sibling domain for CPU27.
- Important symbols/config: `1,3,5,...,47` (odd CPUs).
- Dependencies: Mirrors `core_siblings` mask content.
- Integration role: Validates expansion/serialization of wide sibling CPU sets.
- Risks: Long explicit lists are error-prone in fixture maintenance.
- Study notes: Pattern suggests SMT/NUMA arrangement where this CPU belongs to odd-index thread group.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/topology/die_cpus`
- Purpose: Mask-form die membership for CPU27.
- Important symbols/config: `aaaa,aaaaaaaa`.
- Dependencies: Should match `die_cpus_list`.
- Integration role: Ensures die-level topology is parsed for capability conversion.
- Risks: Same value as package/core_siblings can obscure layer-distinction bugs.
- Study notes: In this fixture, die scope appears equal to package scope.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/topology/die_cpus_list`
- Purpose: List-form die membership.
- Important symbols/config: Odd CPUs `1..47`.
- Dependencies: Companion to `die_cpus`.
- Integration role: Confirms list parser for die topology files.
- Risks: If parser collapses or reorders, strict expected-output tests may fail.
- Study notes: Matches package and core-sibling lists for this CPU fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/topology/die_id`
- Purpose: Numeric die ID fixture.
- Important symbols/config: `1`.
- Dependencies: Interpreted with `die_cpus*` and package IDs.
- Integration role: Allows capability code to map CPU27 to die identity.
- Risks: Kernel exposure of die IDs can vary by platform; tests should keep this fixture platform-emulated, not dynamic.
- Study notes: Same as `physical_package_id` in this data slice, implying 1 die per package (in this fixture).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/topology/package_cpus`
- Purpose: Package-wide CPU membership (mask form) for CPU27.
- Important symbols/config: `aaaa,aaaaaaaa`.
- Dependencies: Must align with `package_cpus_list`.
- Integration role: Package-level topology input for vircaps-to-XML conversion tests.
- Risks: Identical masks across topology layers may reduce sensitivity of negative tests.
- Study notes: Useful baseline for verifying parser stability on repeated values across files.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/topology/package_cpus_list`
- Purpose: Package-wide CPU membership (list form).
- Important symbols/config: Odd CPUs `1..47`.
- Dependencies: Paired with `package_cpus`.
- Integration role: Supports package grouping in generated capabilities.
- Risks: Manual list maintenance burden; omissions create subtle topology distortions.
- Study notes: Mirrors die/core_siblings lists in this fixture segment.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/topology/physical_package_id`
- Purpose: Fixture physical socket/package ID for CPU27.
- Important symbols/config: `1`.
- Dependencies: Related to `package_cpus*` and die/package topology interpretation.
- Integration role: Critical for mapping CPUs to sockets in capability reporting.
- Risks: Misread as zero-based/one-based scheme in custom logic.
- Study notes: Combine with sibling masks to infer this CPU belongs to socket/package 1 subset.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/topology/thread_siblings`
- Purpose: Mask-form SMT thread siblings for CPU27.
- Important symbols/config: `0000,08000008`.
- Dependencies: Companion with `thread_siblings_list`; similar to `core_cpus` in this dataset.
- Integration role: Tests thread-level relationship parsing used by scheduler/topology capability outputs.
- Risks: Conflating thread siblings with core/package siblings causes incorrect pinning decisions downstream.
- Study notes: Indicates CPU27’s sibling thread is CPU3 in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu27/topology/thread_siblings_list`
- Purpose: List-form SMT sibling set for CPU27.
- Important symbols/config: `3,27`.
- Dependencies: Matches `thread_siblings` mask.
- Integration role: Verifies list parser for per-CPU thread topology data.
- Risks: If ordering expectations are strict, normalized output differences may fail tests.
- Study notes: Final consistency check file for the CPU27 pair relationship across cluster/core/thread entries.

