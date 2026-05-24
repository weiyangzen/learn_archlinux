# Research: sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test2/cpu/present

Source group: `group-031808-da718df67a41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test2/cpu/online`

- **Purpose**: Test fixture representing Linux CPU online mask for `linux-test2` host CPU data in libvirt tests.
- **Content meaning**: `0-1` indicates CPUs 0 and 1 are online (range syntax used by kernel/sysfs-style CPU lists).
- **Important symbols/configuration**: The only effective value is the cpulist string `0-1`; parser behavior for ranges is the key thing this exercises.
- **Dependencies**: Consumed by libvirt test code that reads mock host CPU topology/state from fixture files under `virhostcpudata`.
- **Integration role**: Works with sibling files (like `present`) to emulate host CPU availability during deterministic unit/integration tests.
- **Risks**: Very minimal coverage; only a contiguous two-CPU range. Does not exercise sparse masks, offline-present mismatch, or large CPU index handling.
- **Study notes**: Useful baseline fixture for validating cpulist parsing and default assumptions in host CPU detection logic.

### FILE: `sources/virtualization-containers/libvirt/tests/virhostcpudata/linux-test2/cpu/present`

- **Purpose**: Test fixture representing Linux CPU present mask for `linux-test2`.
- **Content meaning**: `0-1` indicates CPUs 0 and 1 are physically/logically present to the kernel.
- **Important symbols/configuration**: Same cpulist range format `0-1`; significance is semantic (`present` vs `online`) rather than syntax.
- **Dependencies**: Used by libvirt host CPU data tests that model `/sys/devices/system/cpu/present`.
- **Integration role**: Paired with `online`; in this fixture both match, implying no offline-but-present CPUs.
- **Risks**: Cannot reveal bugs in logic that differentiates present from online CPUs, because both files currently encode identical masks.
- **Study notes**: Good control case; complementary fixtures with divergence (`present` wider than `online`) would be needed for edge-path confidence.

