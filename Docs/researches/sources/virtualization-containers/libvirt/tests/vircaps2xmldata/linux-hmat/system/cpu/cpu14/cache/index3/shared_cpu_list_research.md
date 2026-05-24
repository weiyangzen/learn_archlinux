# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu14/cache/index3/shared_cpu_list

Source group: `group-029938-981e7b4bc7d7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu14/cache/index3/id`

- **Purpose**: Fixture value for Linux sysfs cache identifier used by `vircaps2xmldata` test data.
- **Important symbol/config**: `14` (cache ID for `cpu14` `index3`).
- **Dependencies**: Consumed together with sibling cache files (`level`, `type`, `size`, `shared_cpu_list`) when test logic reconstructs cache topology.
- **Integration role**: Helps verify libvirt’s capability-to-XML conversion preserves per-cache identity fields.
- **Risks**: If inconsistent with sibling fixtures, tests may pass/fail for wrong reasons (topology mismatch rather than parser logic).
- **Study notes**: In Linux cache sysfs fixtures, `id` is a numeric topology key, not cache size/level metadata.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu14/cache/index3/level`

- **Purpose**: Encodes cache hierarchy level in the test fixture.
- **Important symbol/config**: `3` (L3 cache).
- **Dependencies**: Interpreted with `type=Unified` and `size=16384K` to model a full cache entry.
- **Integration role**: Validates that conversion code emits correct level-specific cache data in generated XML.
- **Risks**: Wrong level value can silently alter expected topology semantics and invalidate HMAT/capability expectations.
- **Study notes**: `index3` does not itself guarantee L3; `level` is the authoritative field.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu14/cache/index3/shared_cpu_list`

- **Purpose**: Declares CPUs sharing this cache in fixture form.
- **Important symbol/config**: `14` (only CPU 14 listed).
- **Dependencies**: Must align with CPU directory (`cpu14`) and cache `id`/`level` for coherent topology.
- **Integration role**: Exercises parser behavior for a non-shared (single-CPU-listed) cache scenario.
- **Risks**: If intended hardware model expects broader sharing, this could under-represent real L3 behavior; as fixture data, correctness depends on test intent.
- **Study notes**: Linux `shared_cpu_list` format can include ranges/lists; this sample uses a single CPU token.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu14/cache/index3/size`

- **Purpose**: Provides cache capacity for this entry.
- **Important symbol/config**: `16384K` (16 MiB in KiB notation).
- **Dependencies**: Parsed with `type` and `level`; unit suffix handling is part of robust fixture consumption.
- **Integration role**: Confirms converter handles kernel-style size strings and maps them into expected capability XML values.
- **Risks**: Unit parsing bugs (`K` vs bytes) can produce incorrect XML capacities without obvious structural failures.
- **Study notes**: Preserve exact string format in fixtures; normalization should happen in parser logic, not fixture mutation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu14/cache/index3/type`

- **Purpose**: Defines cache data/instruction policy for this cache node.
- **Important symbol/config**: `Unified`.
- **Dependencies**: Meaningful only when combined with `level` and `size`; part of complete cache descriptor.
- **Integration role**: Verifies that libvirt capability generation distinguishes unified caches from instruction/data-only types.
- **Risks**: Mis-typed value could skew downstream XML assertions about cache characteristics.
- **Study notes**: Expected domain values are typically `Data`, `Instruction`, or `Unified`; this fixture targets the unified branch.

