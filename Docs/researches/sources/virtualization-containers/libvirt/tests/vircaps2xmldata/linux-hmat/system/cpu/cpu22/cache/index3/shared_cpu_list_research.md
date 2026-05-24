# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu22/cache/index3/shared_cpu_list

Source group: `group-029983-5a3365272fbb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu22/cache/index3/id`
- **Purpose**: Provides cache object identifier for `cpu22` cache `index3`.
- **Important symbol/value**: `22` (numeric ID string).
- **Dependencies**: Interpreted together with sibling cache attributes (`level`, `type`, `size`, `shared_cpu_list`) in the same directory.
- **Integration role**: Helps libvirt test input mimic Linux sysfs cache topology for `vircaps2xml` conversion.
- **Risks**: If parser assumes globally unique IDs, collisions across CPUs/indexes could cause incorrect cache-node mapping.
- **Study notes**: Verify whether libvirt treats `id` as stable/global or only locally meaningful per CPU/index path.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu22/cache/index3/level`
- **Purpose**: Declares cache hierarchy level.
- **Important symbol/value**: `3` (L3 cache).
- **Dependencies**: Meaning depends on `type` and `size`; L3 expectations often differ from L1/L2 in sharing and capacity.
- **Integration role**: Drives generated capability XML cache-level classification in the test fixture.
- **Risks**: Level parsing errors (string vs int) or off-by-one assumptions can mislabel cache topology.
- **Study notes**: Check expected output XML for exact L3 representation and whether HMAT logic relies on level-specific handling.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu22/cache/index3/shared_cpu_list`
- **Purpose**: Encodes CPUs sharing this cache.
- **Important symbol/value**: `22` (only CPU 22 listed).
- **Dependencies**: Cross-validates with CPU topology fixtures and cache `id`/`level`.
- **Integration role**: Affects how libvirt models cache sharing domains in generated capabilities data.
- **Risks**: Single-entry list for L3 is unusual on many systems; if interpreted literally, may represent private/non-shared L3 in this synthetic test. Parser range/list handling bugs could surface here.
- **Study notes**: Compare with neighboring CPU cache fixtures to determine whether this is intentional isolation or fixture simplification.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu22/cache/index3/size`
- **Purpose**: Supplies cache capacity.
- **Important symbol/value**: `16384K` (16 MiB, unit-suffixed string).
- **Dependencies**: Parsed with unit handling logic; interpreted in context of `level=3` and `type=Unified`.
- **Integration role**: Feeds cache-size fields in capability XML output under test.
- **Risks**: Unit parsing (`K`) and conversion consistency (KiB vs KB) can cause numeric mismatches in assertions.
- **Study notes**: Confirm expected XML normalizes size as bytes/KiB consistently with other vircaps2xml fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu22/cache/index3/type`
- **Purpose**: Defines cache data/instruction policy class.
- **Important symbol/value**: `Unified`.
- **Dependencies**: Semantically tied to `level` and `size`; parser likely maps known strings (`Data`, `Instruction`, `Unified`).
- **Integration role**: Determines cache-type tag/attribute in converted capabilities XML.
- **Risks**: Case-sensitive or enum-mapping issues could misclassify cache type and fail tests.
- **Study notes**: Verify libvirt’s accepted cache-type vocabulary and fallback behavior for unknown strings.

