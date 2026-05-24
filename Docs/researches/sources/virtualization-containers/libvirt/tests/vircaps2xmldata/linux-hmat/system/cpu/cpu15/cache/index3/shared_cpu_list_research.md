# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu15/cache/index3/shared_cpu_list

Source group: `group-029943-40e4bc676a90`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu15/cache/index3/id`

- **Purpose**: Fixture value for Linux sysfs cache identifier (`cache/index3/id`) for `cpu15`.
- **Important symbol/config**: `15` (cache ID).
- **Dependencies**: Consumed with sibling cache attributes under the same `index3` directory (`level`, `type`, `size`, `shared_cpu_list`).
- **Integration role**: Helps `vircaps2xml` test logic correlate this cache instance within the synthetic CPU topology input.
- **Risks / study notes**: ID uniqueness/scope assumptions can differ by platform; tests must treat this as fixture data, not universal behavior.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu15/cache/index3/level`

- **Purpose**: Encodes cache hierarchy level for this cache entry.
- **Important symbol/config**: `3` (L3 cache).
- **Dependencies**: Interpreted jointly with `type` and `size` to describe full cache characteristics.
- **Integration role**: Drives capability XML generation for cache level mapping in HMAT-related topology tests.
- **Risks / study notes**: Parser correctness depends on numeric-level handling; mixing up index number vs cache level is a common pitfall.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu15/cache/index3/shared_cpu_list`

- **Purpose**: Specifies CPUs sharing this cache.
- **Important symbol/config**: `15` (only CPU 15 listed).
- **Dependencies**: Should align with CPU directory context (`cpu15`) and cache identity fields.
- **Integration role**: Affects how shared vs private cache topology is represented in generated capabilities.
- **Risks / study notes**: Linux lists may appear as ranges (`0-3,8`); tests should ensure parser handles both singleton and range formats.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu15/cache/index3/size`

- **Purpose**: Provides cache capacity for this entry.
- **Important symbol/config**: `16384K` (16 MiB in sysfs-style unit).
- **Dependencies**: Parsed with `level`/`type`; unit parsing is required.
- **Integration role**: Feeds cache size fields in output capability XML used by regression tests.
- **Risks / study notes**: Unit-suffix parsing (`K`) is a compatibility point; incorrect base/unit conversion can skew reported topology.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-hmat/system/cpu/cpu15/cache/index3/type`

- **Purpose**: Declares cache functional type.
- **Important symbol/config**: `Unified` (combined instruction/data cache).
- **Dependencies**: Must be interpreted with level/size for complete cache description.
- **Integration role**: Influences cache-type tagging in generated capabilities data.
- **Risks / study notes**: Type string normalization matters (`Data`, `Instruction`, `Unified` expected in sysfs-derived fixtures); case/enum mismatches can break tests.

