# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu15/topology/thread_siblings_list

Source group: `group-029944-40159e7a46bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu15/topology/core_id`

- **Purpose**: Sysfs-fixture value for CPU 15’s `core_id` in the `vircaps2xmldata` Linux HMAT test dataset.
- **Important symbol/config**: Value is `0`, meaning logical CPU 15 is mapped to core index 0 within its package/die context.
- **Dependencies**: Consumed by libvirt test logic that parses mocked `/sys/devices/system/cpu/.../topology/*` files.
- **Integration role**: Helps validate capability XML generation from Linux topology inputs; contributes to CPU/core/socket relationship reconstruction.
- **Risks**: If inconsistent with sibling/package fixtures, tests may pass/fail for the wrong reason or mask topology parsing regressions.
- **Study notes**: Interpret only relative to companion topology files (`die_id`, `physical_package_id`, `thread_siblings_list`), not as standalone hardware truth.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu15/topology/die_id`

- **Purpose**: Fixture die identifier for logical CPU 15 in the HMAT-oriented test tree.
- **Important symbol/config**: Value is `0`, indicating die 0 assignment.
- **Dependencies**: Read alongside other topology pseudo-files by libvirt’s host capability parsing tests.
- **Integration role**: Participates in constructing die-level CPU topology in expected generated capabilities XML.
- **Risks**: Ambiguity across architectures where die semantics differ; fixture must stay coherent with expected XML snapshots.
- **Study notes**: Cross-check with socket/package and core mappings to confirm intended NUMA/HMAT topology model.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu15/topology/physical_package_id`

- **Purpose**: Fixture socket/package ID for CPU 15.
- **Important symbol/config**: Value is `15`, implying CPU 15 is in physical package 15 in this synthetic topology.
- **Dependencies**: Used by topology parser and compared against golden XML outputs in `vircaps2xml` tests.
- **Integration role**: Drives socket-level placement; strongly affects how libvirt reports host CPU topology/capabilities.
- **Risks**: Unusual high package ID with core_id/die_id `0` can be intentional sparse numbering; accidental mismatch could create unrealistic topology assumptions.
- **Study notes**: Treat as test-crafted data, potentially designed to stress non-contiguous or per-CPU package mapping behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu15/topology/thread_siblings_list`

- **Purpose**: Fixture for SMT sibling list of logical CPU 15.
- **Important symbol/config**: Value is `15`, meaning no sibling listed beyond itself (effectively single-threaded core view in this fixture).
- **Dependencies**: Parsed with `core_id` and related cpuset/topology files to infer threading topology.
- **Integration role**: Validates libvirt handling of thread sibling parsing and XML emission when SMT sibling set is singleton.
- **Risks**: If surrounding fixture expects SMT pairs, singleton list may cause subtle expectation drift; formatting differences in sibling lists can also break parsers.
- **Study notes**: Compare with other CPUs’ `thread_siblings_list` in same dataset to understand whether this is globally no-SMT or selectively modeled.

