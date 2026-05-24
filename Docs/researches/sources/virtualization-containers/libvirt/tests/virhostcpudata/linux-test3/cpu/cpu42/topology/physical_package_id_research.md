# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu42/topology/physical_package_id

Source group: `group-031889-7ccdab6ae8ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu42/topology/core_id`

- **Purpose**: Test-fixture data point representing Linux CPU topology for logical CPU `42`; this file encodes its **core ID**.
- **Important value/config**: `4` (core index within a package/socket namespace).
- **Dependencies**: Interpreted by libvirt test code that reads sysfs-like topology files under `tests/virhostcpudata/...`; depends on Linux-style semantics of `topology/core_id`.
- **Integration role**: Combined with `physical_package_id` and likely sibling topology files (e.g., thread siblings) to reconstruct host CPU layout during parser/normalization tests.
- **Risks**: If this value is inconsistent with sibling CPUs in the fixture, tests may fail or validate the wrong topology assumptions; ambiguity can occur if consumers assume global uniqueness of `core_id` across packages.
- **Study notes**: Verify whether libvirt logic treats `core_id` as package-local (typical Linux behavior) and check consistency across all `cpu*/topology/core_id` entries in `linux-test3`.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu42/topology/physical_package_id`

- **Purpose**: Test-fixture data point for logical CPU `42`; this file encodes its **physical package/socket ID**.
- **Important value/config**: `2` (socket/package identifier).
- **Dependencies**: Consumed with other topology fields by libvirt host CPU data readers in tests; follows Linux-style `topology/physical_package_id` conventions.
- **Integration role**: Provides socket-level grouping so CPU 42 can be mapped to package `2`; together with `core_id=4`, this anchors CPU 42 in a `(package, core)` tuple.
- **Risks**: Mismatch with other CPUs’ package assignments can break expected NUMA/socket topology in tests; parser behavior may differ if test code assumes contiguous or zero-based package IDs.
- **Study notes**: Cross-check all `physical_package_id` values in `linux-test3` for coherent socket distribution and confirm expected package numbering assumptions in the related libvirt tests.

