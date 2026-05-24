# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/topology/thread_siblings_list

Source group: `group-030142-16e502099718`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/topology/cluster_cpus`
- **Purpose:** Hex cpumask fixture for CPUs in the same cluster as logical CPU 2.
- **Important value:** `00000004,00000004` -> mask resolves to CPUs `2` and `34` (matching list files).
- **Dependencies/Integration:** Consumed with `cluster_cpus_list` by libvirt test parsing of sysfs topology.
- **Risks/Study notes:** `cluster_id=65535` (see below) suggests “no cluster domain”; parser must tolerate mask presence even when cluster ID is sentinel-like.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/topology/cluster_cpus_list`
- **Purpose:** Human-readable cluster membership list for CPU 2.
- **Important value:** `2,34` (SMT pair across node numbering scheme).
- **Dependencies/Integration:** Cross-check target for `cluster_cpus` hex mask decoding.
- **Risks/Study notes:** Any mismatch between list and mask should fail topology consistency checks in tests.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/topology/cluster_id`
- **Purpose:** Cluster domain ID for CPU 2.
- **Important value:** `65535` (commonly used as invalid/undefined sentinel).
- **Dependencies/Integration:** Interpreted alongside `cluster_cpus*`; affects whether cluster topology is emitted.
- **Risks/Study notes:** Sentinel handling is a parser edge case; incorrect treatment may create fake cluster groupings.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/topology/core_cpus`
- **Purpose:** Hex cpumask of logical CPUs sharing the same core as CPU 2.
- **Important value:** `00000004,00000004` -> CPUs `2,34`.
- **Dependencies/Integration:** Paired with `core_cpus_list`, `core_id`, and thread sibling files.
- **Risks/Study notes:** Reinforces SMT width=2 for this core; parser should not assume contiguous numbering.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/topology/core_cpus_list`
- **Purpose:** Readable core-sharing CPU list.
- **Important value:** `2,34`.
- **Dependencies/Integration:** Validation companion to `core_cpus` mask.
- **Risks/Study notes:** Important for tests verifying consistent mask/list conversion logic.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/topology/core_id`
- **Purpose:** Core index within package/die topology.
- **Important value:** `2`.
- **Dependencies/Integration:** Used with sibling masks to build socket/die/core hierarchy.
- **Risks/Study notes:** Core IDs are local identifiers; code must avoid treating them as globally unique without package/die context.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/topology/core_siblings`
- **Purpose:** Hex cpumask for all CPUs in the same package-level sibling domain as CPU 2.
- **Important value:** `0000ffff,0000ffff` -> CPUs `0-15,32-47`.
- **Dependencies/Integration:** Should align with `core_siblings_list` and package-level files.
- **Risks/Study notes:** Large mask tests parser support for multiword masks and nontrivial CPU counts.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/topology/core_siblings_list`
- **Purpose:** Readable package sibling list.
- **Important value:** `0-15,32-47`.
- **Dependencies/Integration:** Mirrors `core_siblings`; anchors expected package membership.
- **Risks/Study notes:** Non-contiguous logical numbering (`0-15` then `32-47`) is intentional and must be preserved.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/topology/die_cpus`
- **Purpose:** Hex cpumask for CPUs in same die as CPU 2.
- **Important value:** `0000000f,0000000f` -> CPUs `0-3,32-35`.
- **Dependencies/Integration:** Works with `die_cpus_list` and `die_id`.
- **Risks/Study notes:** Tests die-level partitioning inside a larger package.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/topology/die_cpus_list`
- **Purpose:** Readable die membership list.
- **Important value:** `0-3,32-35`.
- **Dependencies/Integration:** Cross-check against `die_cpus` mask decoding.
- **Risks/Study notes:** Useful for detecting off-by-word or endian mistakes in cpumask parsers.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/topology/die_id`
- **Purpose:** Die identifier for CPU 2.
- **Important value:** `0`.
- **Dependencies/Integration:** Combined with package/core metadata in libvirt capability XML generation.
- **Risks/Study notes:** Must be interpreted in package scope; same die ID may recur on other packages.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/topology/package_cpus`
- **Purpose:** Hex cpumask for all CPUs in same physical package/socket.
- **Important value:** `0000ffff,0000ffff` -> CPUs `0-15,32-47`.
- **Dependencies/Integration:** Expected to match `package_cpus_list` and package ID files.
- **Risks/Study notes:** Package and core sibling masks matching here indicates one socket domain for this CPU subset.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/topology/package_cpus_list`
- **Purpose:** Readable package membership list.
- **Important value:** `0-15,32-47`.
- **Dependencies/Integration:** Sanity pair for `package_cpus`.
- **Risks/Study notes:** Confirms fixture models a package with 32 logical CPUs (16 cores x 2 threads likely).

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/topology/physical_package_id`
- **Purpose:** Socket/package ID for CPU 2.
- **Important value:** `0`.
- **Dependencies/Integration:** Key index for grouping CPUs into sockets in capability output.
- **Risks/Study notes:** Must align with package masks; disagreement would indicate broken topology snapshot.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/topology/ppin`
- **Purpose:** Processor package identifier value as exported by kernel/sysfs.
- **Important value:** `0x2b63d75919c4014`.
- **Dependencies/Integration:** May be read by tooling/tests that include package identity details.
- **Risks/Study notes:** Potentially sensitive hardware-derived identifier; ensure fixtures are synthetic/acceptable for distribution.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/topology/thread_siblings`
- **Purpose:** Hex cpumask of SMT thread siblings for CPU 2.
- **Important value:** `00000004,00000004` -> CPUs `2,34`.
- **Dependencies/Integration:** Should be consistent with `thread_siblings_list`, `core_cpus*`.
- **Risks/Study notes:** Thread/core equivalence in this fixture implies one SMT pair per core.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu2/topology/thread_siblings_list`
- **Purpose:** Readable SMT sibling list.
- **Important value:** `2,34`.
- **Dependencies/Integration:** Final consistency check for sibling topology parsing.
- **Risks/Study notes:** Good probe for handling sparse logical CPU IDs in SMT pairing logic.

