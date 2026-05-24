# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/info/MB/bandwidth_gran

Source group: `group-030042-62be8b8a7c08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/info/MB/bandwidth_gran`

- **Purpose**: Test-fixture leaf value for AMD `resctrl` Memory Bandwidth (`MB`) capability export.
- **Important symbol/config**: `bandwidth_gran = 1` (granularity step for MB control, as represented in this fixture).
- **Dependencies**: Consumed by libvirt `vircaps2xml` test input parsing for synthetic `resctrl` filesystem trees.
- **Integration role**: Helps drive expected capability XML generation for AMD resctrl scenarios.
- **Risks**: Value is hardware/kernel-model-specific; fixture can become stale if kernel semantics or platform reporting changes.
- **Study notes**: Interpret alongside sibling `MB/*` files; standalone meaning is limited without parser/output expectations.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/info/MB/delay_linear`

- **Purpose**: Fixture flag for MB control behavior metadata.
- **Important symbol/config**: `delay_linear = 0` (boolean-like flag in this dataset).
- **Dependencies**: Parsed as part of the same `resctrl/info/MB` capability block.
- **Integration role**: Contributes to feature-shape validation in AMD capability conversion tests.
- **Risks**: Flag meaning is kernel-defined; wrong assumptions in tests/parsers may hide behavioral mismatches.
- **Study notes**: Check expected XML or parser logic to confirm how `0/1` is mapped.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/info/MB/min_bandwidth`

- **Purpose**: Fixture value for minimum MB setting supported in the synthetic AMD resctrl view.
- **Important symbol/config**: `min_bandwidth = 0`.
- **Dependencies**: Used with other MB parameters (`bandwidth_gran`, `num_closids`, etc.) for capability modeling.
- **Integration role**: Influences boundary/validation behavior in capability extraction tests.
- **Risks**: `0` minimum may be edge-case sensitive in parser validation (e.g., treated as disabled/invalid if logic is strict).
- **Study notes**: Verify whether libvirt expects nonzero minimums on some platforms; compare with non-AMD fixtures.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/resctrl/info/MB/num_closids`

- **Purpose**: Fixture count for available CLOS IDs in MB control domain.
- **Important symbol/config**: `num_closids = 16`.
- **Dependencies**: Tied to Linux `resctrl` MB capability representation and libvirt parser expectations.
- **Integration role**: Defines resource partitioning scale exposed in generated capabilities for this AMD test case.
- **Risks**: Hardcoded cardinality can drift from real hardware profiles; tests may overfit this specific count.
- **Study notes**: Useful anchor for cross-checking allocation-related output fields and limit handling in tests.

