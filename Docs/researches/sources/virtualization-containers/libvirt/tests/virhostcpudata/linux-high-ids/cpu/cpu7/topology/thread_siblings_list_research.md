# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu7/topology/thread_siblings_list

Source group: `group-031200-fce51376fa5e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu7/topology/core_id`
- **Purpose**: Test-fixture value for Linux CPU topology (`sysfs`-style) representing CPU7’s core identifier.
- **Important symbol/config**: `4095` (very high core ID), likely chosen to validate handling of large/non-small topology IDs.
- **Dependencies**: Consumed with sibling/package files in the same fixture tree; meaningful only as part of the `linux-high-ids` dataset.
- **Integration role**: Helps libvirt host CPU data parsing tests ensure IDs are parsed/stored without assumptions like small integer ranges.
- **Risks**: Parser code that casts to narrow types, assumes dense IDs, or uses array indexing by ID could mis-handle this.
- **Study notes**: Compare against `physical_package_id=4095` to see whether tests intentionally align core and package IDs at extreme values.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu7/topology/core_siblings_list`
- **Purpose**: Fixture expressing CPUs sharing the same physical package/socket as CPU7.
- **Important symbol/config**: `4-7` range syntax (Linux list/range format).
- **Dependencies**: Interpreted alongside `physical_package_id` and per-CPU topology entries for CPUs 4–7.
- **Integration role**: Verifies parser support for range-list decoding and package sibling grouping.
- **Risks**: Off-by-one/range parsing bugs or code expecting comma-only lists may misread `4-7`.
- **Study notes**: Cross-check consistency with thread siblings (`6-7`) to confirm package-level group is broader than SMT pair.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu7/topology/physical_package_id`
- **Purpose**: Fixture value for CPU7’s socket/package ID.
- **Important symbol/config**: `4095` high package ID for extreme-value coverage.
- **Dependencies**: Correlates with `core_siblings_list` membership (`4-7`) and other CPUs in same synthetic package.
- **Integration role**: Ensures libvirt topology logic accepts large package IDs and still groups CPUs correctly.
- **Risks**: Any normalization/compression logic that rewrites IDs or assumes low package numbers can cause mismatches.
- **Study notes**: Check tests for whether IDs are treated as opaque labels versus ordinal indices.

### `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-high-ids/cpu/cpu7/topology/thread_siblings_list`
- **Purpose**: Fixture defining SMT/hyperthread siblings for CPU7 at thread level.
- **Important symbol/config**: `6-7`, indicating CPU7 is thread-paired with CPU6.
- **Dependencies**: Should align with topology entries for CPU6 and with higher-level core/package mappings.
- **Integration role**: Exercises parsing of thread sibling masks/lists and correct construction of core-thread relationships.
- **Risks**: Incorrect interpretation of sibling symmetry or range parsing could break vCPU pinning/topology reporting logic in tests.
- **Study notes**: Validate reciprocal relationship in CPU6 fixture (`thread_siblings_list` expected to include `6-7` as well).

