# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu18/cache/index3/shared_cpu_list

Source group: `group-029958-da1267b2ce14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu18/cache/index3/id`

- **Purpose**: Fixture value for sysfs-like cache identifier for `cpu18` cache `index3`.
- **Important symbols/configuration**: `18` (cache ID).
- **Dependencies**: Read by libvirt test logic that parses `.../cpu/*/cache/index*/id` when generating capabilities/XML from mocked host data.
- **Integration role**: Helps preserve stable cache object identity in test conversion output.
- **Risks**: If ID mismatches sibling cache files or parser expectations, tests may fail or produce incorrect cache topology mapping.
- **Study notes**: Compare with other `cpu*/cache/index*/id` fixtures to confirm numbering scheme (per-CPU vs shared cache object ID semantics).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu18/cache/index3/level`

- **Purpose**: Encodes cache hierarchy level for this cache entry.
- **Important symbols/configuration**: `3` (L3 cache).
- **Dependencies**: Consumed by cache/topology parsing in vircaps-to-XML tests.
- **Integration role**: Drives emitted cache level metadata and affects topology interpretation in generated capabilities.
- **Risks**: Wrong level causes semantic regression (e.g., L2/L3 confusion) and can invalidate HMAT/topology expectations.
- **Study notes**: Validate consistency with size/type (`16384K`, `Unified`) and with neighboring CPUs that may share the same L3.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu18/cache/index3/shared_cpu_list`

- **Purpose**: Describes which logical CPUs share this cache.
- **Important symbols/configuration**: `18` (only CPU 18 listed).
- **Dependencies**: Parsed alongside cache level/type/size to build cache-sharing topology.
- **Integration role**: Influences whether cache is modeled as private or shared in test-generated capabilities XML.
- **Risks**: Single-CPU list for an L3 may be intentional for fixture minimalism, but can also hide real-world sharing behavior; wrong lists can skew topology validation.
- **Study notes**: Check other CPUs’ `index3/shared_cpu_list` for cross-reference symmetry (if shared, peer CPUs should reference compatible sets).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu18/cache/index3/size`

- **Purpose**: Provides cache capacity for this entry.
- **Important symbols/configuration**: `16384K` (16 MiB).
- **Dependencies**: Parsed by test code expecting Linux sysfs-style cache size strings with unit suffix.
- **Integration role**: Affects emitted cache size fields in capability XML and related assertions.
- **Risks**: Unit/format parsing issues (`K` suffix) can break conversions; inconsistent size vs topology may lead to unrealistic fixtures.
- **Study notes**: Confirm parser normalization behavior (KiB vs KB representation) in expected XML baselines.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu18/cache/index3/type`

- **Purpose**: Declares cache content type.
- **Important symbols/configuration**: `Unified` (instruction + data).
- **Dependencies**: Consumed with `level`/`size` to classify cache nodes in generated capabilities.
- **Integration role**: Determines cache type attribute in output XML and influences topology correctness checks.
- **Risks**: Type mismatch (e.g., `Data`/`Instruction` vs `Unified`) can produce schema-valid but semantically wrong capabilities output.
- **Study notes**: Verify expected XML enum mapping for `Unified` in vircaps2xml tests and consistency across same-level caches.

