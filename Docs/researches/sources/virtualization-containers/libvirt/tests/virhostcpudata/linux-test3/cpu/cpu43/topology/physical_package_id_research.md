# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu43/topology/physical_package_id

Source group: `group-031891-d096b31a170e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: [`sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu43/topology/core_id`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu43/topology/core_id)

- **Purpose**: Test-fixture value representing Linux sysfs CPU topology field `core_id` for logical CPU `cpu43`.
- **Important symbols/configuration**: Contains scalar value `4` (core index within a package/socket context).
- **Dependencies**: Consumed by libvirt host CPU data parsing/tests that read sysfs-like topology trees under `tests/virhostcpudata/...`.
- **Integration role**: Contributes one datum in a synthetic multi-CPU topology snapshot (`linux-test3`) used to validate topology detection and mapping logic.
- **Risks**:
  - Misinterpreting `core_id` as globally unique (it is typically package-local).
  - Fixture drift if parser expectations change (format, numbering semantics).
- **Study notes**: Verify alongside sibling topology fields (`physical_package_id`, thread siblings, etc.) when reasoning about socket/core/thread reconstruction.

### FILE: [`sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu43/topology/physical_package_id`](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu43/topology/physical_package_id)

- **Purpose**: Test-fixture value for sysfs topology field `physical_package_id` for logical CPU `cpu43`.
- **Important symbols/configuration**: Contains scalar value `1` (socket/package identifier).
- **Dependencies**: Read by the same libvirt test machinery that ingests per-CPU topology files from this fixture tree.
- **Integration role**: Pairs with `core_id=4` to place `cpu43` on package/socket `1`, enabling validation of package-level grouping.
- **Risks**:
  - Architecture/platform differences in package ID semantics can make assumptions brittle.
  - Incorrect package/core pairing in fixtures can produce misleading parser-test outcomes.
- **Study notes**: Best interpreted as part of the full `cpu43/topology/*` set and cross-checked with other CPUs in `linux-test3` for consistency of socket layout.

