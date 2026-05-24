# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu13/topology/physical_package_id

Source group: `group-031989-0152a6131aee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu13/topology/core_id`

- **Purpose**: Test fixture value for CPU topology, representing `cpu13`’s Linux-style `core_id`.
- **Important symbols/configuration**: File content is `1` (single integer, newline-terminated).
- **Dependencies**: Consumed by libvirt host CPU data parsing/tests under `virhostcpudata`; semantically tied to sibling topology fields (`physical_package_id`, thread siblings, etc.) in the same fixture tree.
- **Integration role**: Helps define expected NUMA/socket/core/thread mapping in the `linux-test7` dataset so topology reconstruction logic can be validated deterministically.
- **Risks**:
  - If changed independently from related topology files, fixture coherence breaks and tests may fail or (worse) validate inconsistent topology.
  - Minimal format tolerance: non-integer or whitespace anomalies could affect strict parsers.
- **Study notes**: Treat this as one coordinate in a composite topology model, not meaningful alone; interpret only together with the rest of `cpu13/topology/*`.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test7/cpu/cpu13/topology/physical_package_id`

- **Purpose**: Test fixture value for CPU socket/package membership for `cpu13`.
- **Important symbols/configuration**: File content is `1` (single integer, newline-terminated), indicating package/socket ID 1 within this fixture.
- **Dependencies**: Parsed alongside `core_id` and other per-CPU topology files in the same test dataset.
- **Integration role**: Provides socket-level grouping input used by libvirt test logic that validates host CPU topology detection and normalization.
- **Risks**:
  - Cross-file mismatch (e.g., with other CPUs in package 1) can invalidate expected topology grouping.
  - Assumptions about ID semantics (ordinal vs. physical labeling) must stay consistent with the rest of fixture data.
- **Study notes**: Use in pair with `core_id=1` for `cpu13` to reason about hierarchical placement (package then core); avoid extrapolating full topology from this file alone.

