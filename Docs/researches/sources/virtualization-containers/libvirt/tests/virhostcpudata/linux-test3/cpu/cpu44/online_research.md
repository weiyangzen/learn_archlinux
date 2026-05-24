# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu44/online

Source group: `group-031892-da24f23af6a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test3/cpu/cpu44/online`

**Purpose**
- Sysfs fixture leaf for libvirt host-CPU tests, representing CPU 44’s per-CPU online state.
- Content is `1`, i.e., CPU 44 is online in this mocked topology snapshot.

**Important symbols/configuration**
- Value format matches Linux sysfs convention used by libvirt: integer `0/1` in `.../cpu/cpuN/online`.
- This fixture is consumed indirectly via test-time path remapping from `/sys/devices/system` to `tests/virhostcpudata/linux-test3` (`virFileWrapperAddPrefix(...)` in `virhostcputest.c`).

**Dependencies**
- Reader path in core code: `virHostCPUGetOnline(unsigned int cpu, bool *online)` reads `"%s/cpu/cpu%u/online"` (`src/util/virhostcpu.c:914-929`).
- Group-level map validation in tests reads aggregate `cpu/online` bitmap (`tests/virhostcputest.c:257`), while per-CPU files like this support code paths that query individual CPU state.
- Neighbor topology fixtures (`topology/core_id`, `topology/physical_package_id`) provide complementary placement metadata for the same CPU id.

**Integration role**
- Part of the `linux-test3` mock sysfs tree used in the `virHostCPUGetMap()` test sweep over all fixture directories (`tests/virhostcputest.c:333-353`).
- Ensures fixture completeness/consistency for CPU index 44 when host CPU utilities traverse per-CPU entries.

**Risks**
- If this per-CPU value disagrees with aggregate `cpu/online` bitmap for the same fixture, tests may become misleading or flaky depending on which API path is exercised.
- Minimal file (`"1\n"`) is correct for parser expectations; malformed content would surface as read/parse failures in `virFileReadValueUint`.

**Study notes**
- In Linux sysfs semantics, missing `cpuN/online` is treated by libvirt as implicitly online (`ret == -2 -> tmp = 1`), so explicit `1` here models a hotpluggable/offlinable-capable layout rather than relying on fallback behavior.
- Nearby CPUs (e.g., cpu42–cpu46) also carry `1`, suggesting this fixture region models a contiguous online block.

