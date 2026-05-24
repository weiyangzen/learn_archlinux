# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu35/topology/physical_package_id

Source group: `group-031873-05fc181c0bd8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu35/topology/core_id`

- **Purpose**: Fixture value for Linux CPU topology test data, representing the `core_id` for logical CPU `cpu35`.
- **Important symbols/configuration**: Contains a single scalar value `2`, meaning this logical CPU is mapped to core index `2` within its package/NUMA context (as interpreted by libvirt test logic).
- **Dependencies**: Interpreted together with sibling topology files under the same CPU directory (for example `physical_package_id`, `thread_siblings*`, `core_siblings*` if present) and the parser in libvirt host CPU data tests.
- **Integration role**: Part of a synthetic/recorded `/sys/devices/system/cpu/.../topology` tree used to validate libvirt’s host topology discovery and normalization behavior.
- **Risks**: If this value is inconsistent with sibling topology fixtures, tests may pass/fail for the wrong reason (false topology model, brittle assertions).
- **Study notes**: Verify cross-file consistency for `cpu35` and compare with other `cpu*/topology/core_id` entries to understand socket/core/thread layout expected by `linux-test3`.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu35/topology/physical_package_id`

- **Purpose**: Fixture value for CPU package/socket mapping, giving the `physical_package_id` for logical CPU `cpu35`.
- **Important symbols/configuration**: Single scalar value `1`, indicating this CPU belongs to physical package/socket `1`.
- **Dependencies**: Coupled with `core_id` and other topology mask files for `cpu35`, plus libvirt test readers that emulate sysfs topology ingestion.
- **Integration role**: Helps define multi-socket topology in `linux-test3`, enabling tests of socket-aware CPU enumeration and host capability reporting.
- **Risks**: Socket ID mismatches across CPUs can distort expected topology (especially in tests asserting package counts or pinning behavior).
- **Study notes**: Check all `physical_package_id` files in `linux-test3` to confirm intended socket distribution and validate that `cpu35`’s socket/core pairing is coherent.

