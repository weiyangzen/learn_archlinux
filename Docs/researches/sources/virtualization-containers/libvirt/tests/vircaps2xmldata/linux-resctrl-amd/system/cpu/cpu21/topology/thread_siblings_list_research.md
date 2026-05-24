# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/topology/thread_siblings_list

Source group: `group-030156-0482e32a97d6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/topology/cluster_cpus`
- **Purpose:** Fixture for Linux sysfs `cluster_cpus` mask for logical CPU 21.
- **Important value:** `00200000,00200000` (hex cpumask form).
- **Dependencies/Integration:** Must align with `cluster_cpus_list`; consumed by libvirt capability/topology parsing tests.
- **Risks/Study notes:** Easy to misread multiword masks; validate endian/word-order handling in parser tests.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/topology/cluster_cpus_list`
- **Purpose:** Human-readable CPU list form of cluster membership.
- **Important value:** `21,53`.
- **Dependencies/Integration:** Should be equivalent to `cluster_cpus` bitmask for cross-check in test fixtures.
- **Risks/Study notes:** Any mask/list mismatch can cause false failures or hide parser bugs.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/topology/cluster_id`
- **Purpose:** Cluster identifier for CPU 21 topology node.
- **Important value:** `65535` (commonly a sentinel/unknown-style value).
- **Dependencies/Integration:** Parsed alongside cluster masks to determine cluster awareness behavior.
- **Risks/Study notes:** Sentinel-like IDs can trigger special-case code paths; verify expected libvirt behavior for “no valid cluster id”.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/topology/core_cpus`
- **Purpose:** Core-level cpumask for CPU 21.
- **Important value:** `00200000,00200000`.
- **Dependencies/Integration:** Must match `core_cpus_list`; used to model SMT/thread grouping in topology extraction.
- **Risks/Study notes:** Identical to thread siblings here, implying 2-thread core view in this fixture.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/topology/core_cpus_list`
- **Purpose:** Core-level list format.
- **Important value:** `21,53`.
- **Dependencies/Integration:** Cross-validates `core_cpus` and `thread_siblings_list`.
- **Risks/Study notes:** Duplication across files is intentional but fragile if one file is edited alone.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/topology/core_id`
- **Purpose:** Numeric core index for CPU 21.
- **Important value:** `17`.
- **Dependencies/Integration:** Combined with package/die IDs to reconstruct full CPU hierarchy.
- **Risks/Study notes:** Core IDs are package-scoped on many systems; tests should avoid assuming global uniqueness.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/topology/core_siblings`
- **Purpose:** Mask for CPUs sharing the same package (kernel naming legacy).
- **Important value:** `ffff0000,ffff0000`.
- **Dependencies/Integration:** Must match `core_siblings_list` and package-level files.
- **Risks/Study notes:** Name is historical; semantically package siblings, not just “core” siblings.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/topology/core_siblings_list`
- **Purpose:** List form of package-sibling membership.
- **Important value:** `16-31,48-63`.
- **Dependencies/Integration:** Should align with `package_cpus_list`; used by topology normalization logic.
- **Risks/Study notes:** Range parsing correctness is critical (`a-b,c-d` format).

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/topology/die_cpus`
- **Purpose:** Die-level cpumask for CPU 21.
- **Important value:** `00f00000,00f00000`.
- **Dependencies/Integration:** Paired with `die_cpus_list`/`die_id` for die topology in vircaps test input.
- **Risks/Study notes:** Die granularity matters for NUMA/cache/resource partitioning interpretations.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/topology/die_cpus_list`
- **Purpose:** Die membership in list form.
- **Important value:** `20-23,52-55`.
- **Dependencies/Integration:** Should decode to same set as `die_cpus`.
- **Risks/Study notes:** Useful sanity check that CPU 21 sits inside this contiguous die slice.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/topology/die_id`
- **Purpose:** Die identifier for this CPU.
- **Important value:** `6`.
- **Dependencies/Integration:** Used with package/core IDs to test hierarchical mapping.
- **Risks/Study notes:** ID semantics can differ across architectures; tests should assert parser output, not universal numbering meaning.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/topology/package_cpus`
- **Purpose:** Package-level cpumask.
- **Important value:** `ffff0000,ffff0000`.
- **Dependencies/Integration:** Mirrors `core_siblings` in this kernel layout.
- **Risks/Study notes:** Redundant representations can drift; keep package and siblings fixtures synchronized.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/topology/package_cpus_list`
- **Purpose:** Package-level CPU ranges in list format.
- **Important value:** `16-31,48-63`.
- **Dependencies/Integration:** Must match `package_cpus` and `core_siblings_list`.
- **Risks/Study notes:** Confirms CPU 21 belongs to physical package subset, not full system.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/topology/physical_package_id`
- **Purpose:** Socket/package numeric ID.
- **Important value:** `1`.
- **Dependencies/Integration:** Critical for libvirt host topology capability generation.
- **Risks/Study notes:** Multi-socket assumptions in higher-level code should be verified against this fixture.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/topology/ppin`
- **Purpose:** Processor package identifier value from sysfs.
- **Important value:** `0x2b63d75919c401b`.
- **Dependencies/Integration:** Primarily a raw topology/identity artifact; may be ignored by some parsers.
- **Risks/Study notes:** Potentially sensitive hardware identifier in real environments; safe here as test data.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/topology/thread_siblings`
- **Purpose:** SMT thread sibling cpumask.
- **Important value:** `00200000,00200000`.
- **Dependencies/Integration:** Should align with `thread_siblings_list`; used to infer threads-per-core.
- **Risks/Study notes:** Same mask as `core_cpus` here indicates this fixture models one SMT pair for the core.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu21/topology/thread_siblings_list`
- **Purpose:** SMT sibling list for CPU 21.
- **Important value:** `21,53`.
- **Dependencies/Integration:** Cross-check target for mask decoding and sibling grouping logic.
- **Risks/Study notes:** Key assertion point for parser correctness in hyperthread/SMT topology reporting.

