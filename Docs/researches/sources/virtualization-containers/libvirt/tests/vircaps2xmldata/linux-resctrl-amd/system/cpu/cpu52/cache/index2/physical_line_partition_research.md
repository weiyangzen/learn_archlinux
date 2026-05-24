# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu52/cache/index2/physical_line_partition

Source group: `group-030392-a05a1fc92805`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu52/cache/index2/coherency_line_size`
- Purpose: Fixture value for sysfs cache attribute `coherency_line_size` at `cpu52/cache/index2`.
- Important config/symbol: `64` (bytes), the cache line size used in cache geometry calculations.
- Dependencies/integration: Consumed with other `index2/*` files by libvirt test logic that reconstructs host cache topology for `vircaps2xml` output.
- Risks/study notes: Unit interpretation must stay bytes; mismatched assumptions (e.g., bits/KiB) would skew derived cache model validation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu52/cache/index2/id`
- Purpose: Fixture for cache instance identifier.
- Important config/symbol: `48`, likely unique cache ID across CPUs for this cache object.
- Dependencies/integration: Used alongside `shared_cpu_list/map` to correlate which logical CPUs share this cache.
- Risks/study notes: ID semantics can be platform/kernel-dependent; tests should avoid over-assuming global ordering meaning.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu52/cache/index2/level`
- Purpose: Encodes cache hierarchy level for `index2`.
- Important config/symbol: `2` (L2 cache).
- Dependencies/integration: Parser combines `level` with `type`, `size`, and associativity fields to emit cache descriptors in capabilities XML.
- Risks/study notes: Incorrect level mapping would misclassify cache in guest placement/topology logic tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu52/cache/index2/number_of_sets`
- Purpose: Cache geometry input.
- Important config/symbol: `2048` sets.
- Dependencies/integration: Works with `coherency_line_size`, `ways_of_associativity`, and `physical_line_partition` to match total size.
- Risks/study notes: Geometry consistency check: `2048 * 64 * 8 * 1 = 1,048,576` bytes, aligning with `1024K`; good fixture coherence.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu52/cache/index2/physical_line_partition`
- Purpose: Captures physical line partitioning factor.
- Important config/symbol: `1` (no extra partition multiplier).
- Dependencies/integration: Multiplies into cache-size geometry equations in consumers.
- Risks/study notes: Often constant on many systems; parser should still treat as numeric input, not hardcoded.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu52/cache/index2/shared_cpu_list`
- Purpose: Human-readable CPU sharing set for this cache.
- Important config/symbol: `20,52` indicates CPUs 20 and 52 share this L2.
- Dependencies/integration: Cross-checks with `shared_cpu_map`; informs sibling/cache-sharing relationships in capability modeling.
- Risks/study notes: List format is kernel/sysfs style CSV ranges; parser robustness to ranges vs explicit IDs is important.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu52/cache/index2/shared_cpu_map`
- Purpose: Bitmask form of cache-sharing CPUs.
- Important config/symbol: `00100000,00100000` (hex mask segments).
- Dependencies/integration: Alternative to `shared_cpu_list`; some code paths may prefer one format for topology derivation.
- Risks/study notes: Endianness/segment-order parsing is error-prone; must align mask interpretation with kernel cpumap conventions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu52/cache/index2/size`
- Purpose: Declares cache capacity.
- Important config/symbol: `1024K` (1 MiB).
- Dependencies/integration: Should match computed geometry (`sets * line * ways * partition`), used in generated capabilities cache blocks.
- Risks/study notes: `K` here is sysfs textual unit; code should normalize consistently (KiB vs KB expectations in downstream XML/tests).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu52/cache/index2/type`
- Purpose: Encodes functional cache type.
- Important config/symbol: `Unified` (instruction + data).
- Dependencies/integration: Combined with `level` to classify as unified L2 in topology export.
- Risks/study notes: Enum/string matching must be strict enough for known values but tolerant to kernel spelling/case differences if applicable.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu52/cache/index2/uevent`
- Purpose: Placeholder sysfs `uevent` file content in fixture.
- Important config/symbol: Empty content.
- Dependencies/integration: Indicates this test path likely does not rely on uevent metadata for cache parsing.
- Risks/study notes: Empty file handling should be non-fatal; avoid parser assumptions that all sysfs files are populated.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu52/cache/index2/ways_of_associativity`
- Purpose: Cache associativity parameter.
- Important config/symbol: `8` ways.
- Dependencies/integration: Critical input for cache geometry and potential XML reporting of associativity.
- Risks/study notes: Must be parsed as integer; together with sets/line size validates fixture’s internal consistency with `size=1024K`.

