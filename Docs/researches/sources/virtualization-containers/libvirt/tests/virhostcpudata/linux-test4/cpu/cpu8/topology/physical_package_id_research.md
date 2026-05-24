# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu8/topology/physical_package_id

Source group: `group-031948-bfc0cc9bcfed`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu8/topology/core_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu8/topology/core_id)
- **Purpose**: Test-fixture value for CPU8’s Linux topology `core_id`, mirroring `/sys/devices/system/cpu/cpu8/topology/core_id`.
- **Important symbol/configuration**: Contains `0` (single integer, newline-terminated), indicating logical CPU8 belongs to core index 0 within its package/topology namespace.
- **Dependencies**: Consumed by libvirt host CPU topology test parsing logic (`virhostcpudata` fixtures) that expects Linux sysfs-style numeric text files.
- **Integration role**: Combined with sibling topology fixture files (notably `physical_package_id`) to reconstruct expected socket/core/thread mapping in `linux-test4`.
- **Risks**: If this value is inconsistent with other per-CPU fixture files, tests can fail with misleading topology-detection regressions.
- **Study notes**: Treat as data, not code; accuracy is in cross-file coherence (core IDs repeating across SMT siblings, package alignment across CPUs).

### [sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu8/topology/physical_package_id](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test4/cpu/cpu8/topology/physical_package_id)
- **Purpose**: Test-fixture value for CPU8’s socket/package assignment, mirroring Linux sysfs `physical_package_id`.
- **Important symbol/configuration**: Contains `1`, meaning CPU8 is modeled as belonging to physical package/socket 1.
- **Dependencies**: Relies on parser behavior that reads plain integer contents from sysfs-like fixture trees in libvirt tests.
- **Integration role**: Works with `core_id` and other CPU topology fixture entries to validate multi-socket topology interpretation in `linux-test4`.
- **Risks**: Wrong package ID can silently skew expected NUMA/socket layout assumptions and produce false positives/negatives in host CPU topology tests.
- **Study notes**: Verify this against neighboring CPU fixture directories to confirm socket boundary patterns and expected distribution across package IDs.

