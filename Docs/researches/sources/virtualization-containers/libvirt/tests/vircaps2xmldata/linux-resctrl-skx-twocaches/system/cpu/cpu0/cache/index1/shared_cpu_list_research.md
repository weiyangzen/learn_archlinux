# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx-twocaches/system/cpu/cpu0/cache/index1/shared_cpu_list

Source group: `group-030876-a5e1ac5e81c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx-twocaches/system/cpu/cpu0/cache/index1/id`
- **Purpose**: Fixture value for cache instance identifier in a mocked Linux `sysfs` CPU cache tree.
- **Important symbol/config**: `id = 1` (cache ID, not CPU ID).
- **Dependencies**: Interpreted with sibling cache attributes (`level`, `type`, `size`, sharing fields) by libvirt capability parsing tests.
- **Integration role**: Helps libvirt map/cache-group this L3 entry when building capabilities XML for resctrl scenarios.
- **Risks**: ID meaning is kernel/sysfs-convention-dependent; brittle if parser assumes global uniqueness beyond fixture scope.
- **Study notes**: In tests, verify whether `id` is used for grouping or only informational output.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx-twocaches/system/cpu/cpu0/cache/index1/level`
- **Purpose**: Declares cache hierarchy level for this mocked cache entry.
- **Important symbol/config**: `level = 3` (L3 cache).
- **Dependencies**: Must align with `type=Unified`, `size=33M`, and sharing metadata to represent LLC topology.
- **Integration role**: Drives libvirt logic that identifies last-level cache and resctrl-relevant cache domains.
- **Risks**: Wrong level would misclassify cache (e.g., L2 vs LLC) and skew generated capabilities.
- **Study notes**: L3 designation is central for CAT/CDP-related topology reasoning in resctrl tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx-twocaches/system/cpu/cpu0/cache/index1/shared_cpu_list`
- **Purpose**: Human-readable CPU list sharing this cache.
- **Important symbol/config**: `shared_cpu_list = 0` (only CPU0 shares this cache in fixture view).
- **Dependencies**: Should be consistent with `shared_cpu_map` and with other CPUs’ mirrored cache directories in full fixture.
- **Integration role**: Used to infer cache-sharing domains/topology in capability generation.
- **Risks**: Single-CPU list may represent partial fixture slice; misread as real hardware behavior if taken out of test context.
- **Study notes**: Compare with other CPU entries to confirm whether this file models one of two LLC clusters (`twocaches`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx-twocaches/system/cpu/cpu0/cache/index1/shared_cpu_map`
- **Purpose**: Bitmask form of CPUs sharing the cache.
- **Important symbol/config**: `shared_cpu_map = 001` (bitmask indicating CPU0 in this local fixture encoding).
- **Dependencies**: Kernel-style CPU mask formatting; must semantically match `shared_cpu_list`.
- **Integration role**: Alternate machine-readable sharing source for parsers preferring masks.
- **Risks**: Parsing bugs around mask width/endianness/formatting (hex groups, commas) are common; fixture keeps a simple case.
- **Study notes**: Useful for testing consistency checks between list and map representations.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx-twocaches/system/cpu/cpu0/cache/index1/size`
- **Purpose**: Encodes cache capacity for this entry.
- **Important symbol/config**: `size = 33M`.
- **Dependencies**: Unit parsing (`M`) and normalization logic in libvirt test target.
- **Integration role**: Feeds capabilities output describing cache resources relevant to virtualization scheduling/resctrl exposure.
- **Risks**: Non-power-of-two-like value (`33M`) can expose parser assumptions or rounding bugs.
- **Study notes**: Good fixture value for validating robust size parsing, not just “typical” binary multiples.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-skx-twocaches/system/cpu/cpu0/cache/index1/type`
- **Purpose**: States cache type classification.
- **Important symbol/config**: `type = Unified`.
- **Dependencies**: Interpreted together with `level=3` to model a unified LLC.
- **Integration role**: Affects how cache is represented in capabilities XML and whether instruction/data split logic is bypassed.
- **Risks**: Incorrect type would alter topology semantics and potentially resctrl feature interpretation.
- **Study notes**: Confirms this fixture targets unified-cache paths, not split I/D cache handling.

