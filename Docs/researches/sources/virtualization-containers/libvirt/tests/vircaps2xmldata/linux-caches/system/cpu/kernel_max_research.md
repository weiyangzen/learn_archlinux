# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/kernel_max

Source group: `group-029861-d12b47481b8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/kernel_max`
- **Purpose**: Test fixture value mirroring `/sys/devices/system/cpu/kernel_max`, used by libvirt capability parsing tests (`vircaps2xml`) for Linux CPU/cache discovery.
- **Important symbols/configuration**: Contains `63`, meaning the kernel CPU index ceiling is CPU63 (possible ID range `0..63`).
- **Dependencies**: Consumed by libvirt test code that parses sysfs-style CPU metadata; logically paired with `present`/`online` files in the same fixture tree.
- **Integration role**: Provides the upper bound context for CPU index space while other files describe actually present/active CPUs.
- **Risks**: If tests assume `kernel_max` equals active CPU count, results can be wrong; sparse/offline CPU-ID scenarios are easy to miss.
- **Study notes**: Treat `kernel_max` as a *capacity/index limit*, not evidence that all CPUs exist or are online.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/online`
- **Purpose**: Fixture for `/sys/devices/system/cpu/online`, indicating currently online CPUs in this synthetic test environment.
- **Important symbols/configuration**: `0-7` encodes CPUs 0 through 7 online (8 logical CPUs active).
- **Dependencies**: Parsed by libvirt CPU capability/topology logic; should be interpreted alongside `present` and `kernel_max`.
- **Integration role**: Drives runtime-available CPU set in capability XML generation tests.
- **Risks**: Range parsing bugs (`0-7`, comma/range mixes) can break capability output; conflating online with present may hide hotplug/offline handling issues.
- **Study notes**: This file reflects *current online state*, which can be narrower than `present` and much narrower than `kernel_max`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/present`
- **Purpose**: Fixture for `/sys/devices/system/cpu/present`, defining CPUs physically/architecturally present to the kernel.
- **Important symbols/configuration**: `0-7` means CPUs 0–7 are present (8 CPUs present).
- **Dependencies**: Used by sysfs parsers in libvirt tests; compared against `online` for active subset semantics.
- **Integration role**: Establishes baseline CPU existence for capability generation, independent of online/offline transitions.
- **Risks**: If parser/test logic doesn’t distinguish `present` from `online`, hotplug and offline CPU behaviors can be misrepresented.
- **Study notes**: In this fixture, `present == online` (both `0-7`), so it represents a simple non-sparse case; edge cases require separate fixtures.

