# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu10/topology/thread_siblings_list

Source group: `group-029842-a88fa0cc5057`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu10/topology/core_id`

- **Purpose**: Fixture value for Linux sysfs CPU topology, giving CPU10’s core identifier.
- **Important symbol/config**: `10` (core ID for logical CPU `cpu10`).
- **Dependencies**: Consumed with sibling/package topology files in the same `cpu10/topology/` directory.
- **Integration role**: Helps libvirt test logic map per-CPU topology into capability XML (`vircaps2xml` path).
- **Risks**: Must stay consistent with `thread_siblings_list` and package-level sibling data; mismatches can cause incorrect topology modeling in tests.
- **Study notes**: In Linux topology fixtures, `core_id` is per-socket core identity, not a global unique host CPU index guarantee.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu10/topology/core_siblings_list`

- **Purpose**: Encodes CPUs considered core siblings for CPU10 (sysfs list format).
- **Important symbol/config**: `8-11` (range syntax).
- **Dependencies**: Parsed alongside `physical_package_id`; sibling range should align with CPUs in the same package/socket fixture data.
- **Integration role**: Validates libvirt parsing of Linux cpulist ranges and package-level CPU grouping during capability generation.
- **Risks**: Off-by-one/range parse issues (`8-11`) are a common parser edge; inconsistent ranges across CPUs can produce asymmetric topology.
- **Study notes**: Good fixture for testing range handling (not just single CPU IDs).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu10/topology/physical_package_id`

- **Purpose**: Declares socket/package membership for CPU10.
- **Important symbol/config**: `2` (package/socket ID).
- **Dependencies**: Should correlate with `core_siblings_list` and equivalent files for CPUs 8-11 in this dataset.
- **Integration role**: Used by topology aggregation logic to build socket/core/thread hierarchy in generated capabilities XML.
- **Risks**: If package ID conflicts with sibling lists, tests may pass malformed host topology assumptions or fail unpredictably.
- **Study notes**: Package IDs are kernel-reported identifiers and may be non-zero/non-contiguous across systems; fixtures should reflect intended scenario explicitly.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-basic/system/cpu/cpu10/topology/thread_siblings_list`

- **Purpose**: Captures hardware-thread siblings for CPU10.
- **Important symbol/config**: `10` (singleton cpulist).
- **Dependencies**: Interpreted with `core_id`; singleton implies no sibling hyperthread in fixture for this core.
- **Integration role**: Exercises libvirt behavior for non-SMT (or effectively single-threaded-per-core) topology entries.
- **Risks**: If other CPUs in same core unexpectedly list multi-thread siblings, topology becomes internally inconsistent.
- **Study notes**: Useful contrast fixture versus SMT cases (where this file would contain multiple IDs like `10,42` or range forms).

