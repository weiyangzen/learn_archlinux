# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu1/topology/thread_siblings_list

Source group: `group-032031-1ffba5782cf1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu1/topology/core_id`

- **Purpose:** Fixture value for Linux CPU topology test data; represents `cpu1`’s core index within its socket/package.
- **Important symbol/config:** Content is `0`, matching Linux sysfs `topology/core_id` semantics.
- **Dependencies:** Consumed by libvirt host CPU topology parsing logic in `virhostcpudata` tests; interpreted alongside package/thread sibling files.
- **Integration role:** Helps reconstruct CPU hierarchy (logical CPU -> core -> package) for deterministic unit/integration test expectations.
- **Risks:** If this value drifts from related fixture files (`thread_siblings_list`, package IDs of sibling CPUs), tests may pass/fail for wrong reasons or encode invalid topology.
- **Study notes:** With `cpu1`’s sibling list `1,5`, this suggests CPU1 and CPU5 share core `0` (SMT pair) in this test snapshot.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu1/topology/physical_package_id`

- **Purpose:** Fixture value identifying which physical CPU package/socket `cpu1` belongs to.
- **Important symbol/config:** Content is `1` (sysfs `topology/physical_package_id` format).
- **Dependencies:** Used with `core_id` and other CPUs’ package IDs to validate socket-level topology detection.
- **Integration role:** Distinguishes multi-socket layout in test dataset (`linux-test8`), affecting NUMA/socket-aware host capability modeling.
- **Risks:** Inconsistent package IDs across related fixture CPUs can silently invalidate topology realism and reduce test fidelity.
- **Study notes:** Indicates this fixture models at least a second socket/package (ID `1`), not a single-socket-only host.

## `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu1/topology/thread_siblings_list`

- **Purpose:** Fixture for SMT/thread sibling mapping for `cpu1`.
- **Important symbol/config:** Content is `1,5`, Linux list format for logical CPUs sharing one physical core.
- **Dependencies:** Must align with each sibling CPU’s `core_id`/`physical_package_id`; parser must handle comma/range formats used by sysfs.
- **Integration role:** Validates libvirt’s ability to derive hyperthread relationships from host-provided topology files.
- **Risks:** Asymmetric sibling definitions (e.g., `cpu1` lists `5` but `cpu5` doesn’t list `1`) or mismatch with core/package files can create subtle topology parsing regressions.
- **Study notes:** Together with `core_id=0`, this encodes a two-thread core in package `1`; useful checkpoint when tracing expected topology graphs in tests.

