# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu14/topology/thread_siblings_list

Source group: `group-029846-3e29ae42cf76`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu14/topology/core_id`

- **Purpose:** Fixture value for Linux sysfs CPU topology; records CPU14’s core identifier as `14`.
- **Important symbol/config:** `14` (core ID) indicates the logical core index used by topology parsing.
- **Dependencies:** Consumed with sibling/package topology files under the same `cpu14/topology` directory.
- **Integration role:** Helps libvirt test logic reconstruct host CPU topology when converting capabilities to XML.
- **Risks:** If interpreted as globally unique across sockets without package context, topology modeling can be wrong.
- **Study notes:** Compare with `physical_package_id` and sibling lists to distinguish “core number” from socket/thread grouping.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu14/topology/core_siblings_list`

- **Purpose:** Fixture for CPUs sharing the same physical package/socket as CPU14: `12-15`.
- **Important symbol/config:** Range `12-15` encodes package siblings in Linux list format.
- **Dependencies:** Should align with package ID and neighboring CPU topology files (`cpu12..cpu15`).
- **Integration role:** Used by test parsers to derive socket membership and validate package-level grouping in generated XML.
- **Risks:** Parsing range syntax incorrectly (e.g., treating as string, not expanded set) can break socket topology results.
- **Study notes:** Validate consistency: CPUs in this range should report the same `physical_package_id`.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu14/topology/physical_package_id`

- **Purpose:** Fixture for CPU14 socket/package assignment; value is `3`.
- **Important symbol/config:** `3` denotes physical CPU package (socket) index.
- **Dependencies:** Interpreted together with `core_siblings_list` to map package membership.
- **Integration role:** Key input for libvirt’s host CPU topology model and socket count derivation in capability XML tests.
- **Risks:** Assumptions about contiguous package numbering may fail on unusual systems; tests must rely on explicit IDs.
- **Study notes:** Cross-check with all CPUs in `12-15`; they should share package ID `3` if fixture is coherent.

## `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu14/topology/thread_siblings_list`

- **Purpose:** Fixture for SMT/thread siblings of CPU14; value `14` indicates no sibling thread listed.
- **Important symbol/config:** Single-entry list `14` implies CPU14 is alone in its thread sibling set (SMT disabled or 1 thread/core in this fixture).
- **Dependencies:** Interacts with `core_id` and possible sibling data from other CPUs for SMT interpretation.
- **Integration role:** Drives whether libvirt test output models hyperthreading pairs or single-thread cores.
- **Risks:** Misreading singleton thread list as missing data could cause false SMT assumptions in capability conversion.
- **Study notes:** Compare with other CPUs’ `thread_siblings_list` in this dataset to confirm fixture-wide SMT pattern.

