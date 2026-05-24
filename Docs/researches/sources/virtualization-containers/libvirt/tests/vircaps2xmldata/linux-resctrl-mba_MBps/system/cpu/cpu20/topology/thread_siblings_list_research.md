# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/topology/thread_siblings_list

Source group: `group-030624-60aa63dde2c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/topology/cluster_cpus`
- Purpose: Fixture copy of Linux `cluster_cpus` cpumask for logical CPU 20.
- Important value: `1000,00100000` (hex cpumask) encodes CPUs 20 and 44.
- Dependencies: Must agree with `cluster_cpus_list` and parser logic that reads comma-separated hex masks.
- Integration role: Input to libvirt `vircaps2xmldata` topology/capability test expectations.
- Risks/study notes: Endianness/bit-position parsing mistakes will desync mask vs list-based assertions.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/topology/cluster_cpus_list`
- Purpose: Human-readable list form of `cluster_cpus`.
- Important value: `20,44` indicates CPU20 shares cluster with CPU44.
- Dependencies: Must map exactly to `cluster_cpus` bitmask.
- Integration role: Lets tests verify both list-path and mask-path topology parsing.
- Risks/study notes: Any mismatch with mask file can cause false failures in capability conversion tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/topology/cluster_id`
- Purpose: Cluster identifier for CPU20 in the fixture topology.
- Important value: `10`.
- Dependencies: Interpreted alongside cluster peer files (`cluster_cpus*`).
- Integration role: Helps model hierarchical CPU grouping in generated capabilities XML.
- Risks/study notes: ID is local to this fixture; avoid assuming global hardware semantics beyond test data.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/topology/core_cpus`
- Purpose: Core-level cpumask for CPU20 (threads in same physical core).
- Important value: `1000,00100000` => CPUs 20 and 44.
- Dependencies: Should match `core_cpus_list` and `thread_siblings*`.
- Integration role: Verifies hyperthread/core topology extraction in test pipeline.
- Risks/study notes: If parser treats mask chunk order incorrectly, sibling mapping breaks.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/topology/core_cpus_list`
- Purpose: List representation of same-core CPUs.
- Important value: `20,44`.
- Dependencies: Coupled to `core_cpus` mask and `core_id`.
- Integration role: Alternate source path for topology normalization in tests.
- Risks/study notes: Confirms this fixture models 2-way SMT at core level for CPU20.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/topology/core_id`
- Purpose: Physical core identifier for CPU20.
- Important value: `5`.
- Dependencies: Interpreted with `core_cpus*` and package/die grouping.
- Integration role: Supports deterministic core indexing in expected capabilities.
- Risks/study notes: ID uniqueness is typically package-scoped; tests should not over-assume cross-package uniqueness.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/topology/core_siblings`
- Purpose: Package-level sibling cpumask (all CPUs sharing socket/package with CPU20).
- Important value: `5555,55555555` => even CPUs `0..46`.
- Dependencies: Must align with `core_siblings_list`, `die_cpus*`, and `package_cpus*`.
- Integration role: Drives NUMA/package topology serialization checks.
- Risks/study notes: Pattern implies fixture models one package with only even-numbered logical CPUs in this subset.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/topology/core_siblings_list`
- Purpose: List form of package/core-sibling domain for CPU20.
- Important value: `0,2,4,...,46` (all even CPUs).
- Dependencies: Must be equivalent to `core_siblings` mask.
- Integration role: Enables straightforward textual validation of wide cpumask domains.
- Risks/study notes: Large sibling domains are sensitive to ordering and delimiter handling in parsers.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/topology/die_cpus`
- Purpose: Die-level cpumask for CPU20.
- Important value: `5555,55555555` (same domain as `core_siblings` in this fixture).
- Dependencies: Should match `die_cpus_list` and `die_id`.
- Integration role: Tests behavior when die/package/core-sibling scopes may collapse to same set.
- Risks/study notes: Important edge case: multiple topology layers can legitimately share identical CPU sets.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/topology/die_cpus_list`
- Purpose: List representation of die membership for CPU20.
- Important value: even CPUs `0..46`.
- Dependencies: Pair with `die_cpus` mask.
- Integration role: Confirms die-domain parsing from list-based sysfs files.
- Risks/study notes: Redundancy with other domains is intentional fixture data, not necessarily parser bug.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/topology/die_id`
- Purpose: Die identifier for CPU20.
- Important value: `0`.
- Dependencies: Used with `die_cpus*`.
- Integration role: Supports die topology nodes in generated capabilities XML.
- Risks/study notes: Single-die fixture; code paths for multi-die systems may need separate coverage.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/topology/package_cpus`
- Purpose: Package/socket cpumask for CPU20.
- Important value: `5555,55555555`.
- Dependencies: Must mirror `package_cpus_list` and `physical_package_id`.
- Integration role: Feeds socket-level grouping in CPU capability export.
- Risks/study notes: Same-set-as-die scenario helps ensure layer labels are preserved even when memberships match.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/topology/package_cpus_list`
- Purpose: List form of package membership.
- Important value: even CPUs `0..46`.
- Dependencies: Consistency required with `package_cpus`.
- Integration role: Cross-check path for socket grouping parse logic.
- Risks/study notes: Useful for validating normalization from list to internal bitset without data loss.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/topology/physical_package_id`
- Purpose: Socket/package ID for CPU20.
- Important value: `0`.
- Dependencies: Interpreted with `package_cpus*`.
- Integration role: Anchors CPU20 to package 0 in expected topology model.
- Risks/study notes: Single-package fixture; does not exercise multi-socket ID differentiation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/topology/thread_siblings`
- Purpose: SMT thread sibling cpumask for CPU20.
- Important value: `1000,00100000` => thread pair `{20,44}`.
- Dependencies: Must align with `thread_siblings_list` and core-level files.
- Integration role: Verifies SMT awareness in capability translation.
- Risks/study notes: If SMT is disabled/ignored in code paths, this pairing is where regressions appear first.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu20/topology/thread_siblings_list`
- Purpose: List form of SMT siblings for CPU20.
- Important value: `20,44`.
- Dependencies: Equivalent to `thread_siblings` mask.
- Integration role: Simple, explicit assertion target for sibling parsing tests.
- Risks/study notes: Confirms fixture’s core threading factor is 2 for CPU20; keep synchronized with all `*_cpus*` sibling files.

