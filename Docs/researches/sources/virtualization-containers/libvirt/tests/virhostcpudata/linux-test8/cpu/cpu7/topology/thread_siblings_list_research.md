# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu7/topology/thread_siblings_list

Source group: `group-032151-c06ffb054dc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu7/topology/core_id`

- **Purpose**: Test fixture value representing Linux sysfs CPU topology for logical CPU `cpu7`; identifies which core this thread belongs to.
- **Important symbol/config**: Value `1` means `cpu7` is on core ID 1 (core numbering is package-local in Linux topology exports).
- **Dependencies**: Consumed by libvirt host CPU data parsing tests under `virhostcpudata` (mocking `/sys/devices/system/cpu/.../topology/core_id`).
- **Integration role**: Combined with sibling/package files to validate libvirt’s reconstruction of socket/core/thread topology.
- **Risks**: Easy to misread as globally unique core index; on multi-socket systems, same `core_id` can appear in multiple packages.
- **Study notes**: Interpret `core_id` only together with `physical_package_id` for uniqueness.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu7/topology/physical_package_id`

- **Purpose**: Fixture for socket/package association of `cpu7`.
- **Important symbol/config**: Value `3` maps `cpu7` to physical CPU package/socket 3.
- **Dependencies**: Read by topology parsing logic/tests that model host CPU layout from sysfs.
- **Integration role**: Disambiguates cores across sockets; pairs with `core_id=1` to identify physical core location as `(package 3, core 1)`.
- **Risks**: If test expectations assume contiguous/zero-based package IDs universally, portability assumptions can break.
- **Study notes**: Validate that libvirt treats package IDs as observed labels, not normalized indices.

## FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test8/cpu/cpu7/topology/thread_siblings_list`

- **Purpose**: Fixture describing SMT sibling threads for `cpu7`.
- **Important symbol/config**: Value `3,7` indicates logical CPUs 3 and 7 are hardware threads of the same core.
- **Dependencies**: Used with `core_id`/`package_id` to verify thread grouping logic and vCPU pinning/topology interpretation.
- **Integration role**: Confirms hyperthread pairing in the synthetic host dataset; supports checks that libvirt derives correct threads-per-core.
- **Risks**: Parser bugs can arise from list/range formats (`3,7` vs `0-3` patterns seen on other systems); tests should cover both forms.
- **Study notes**: Here, `cpu7`’s sibling `cpu3` should resolve to same `(package 3, core 1)` in corresponding fixture files.

