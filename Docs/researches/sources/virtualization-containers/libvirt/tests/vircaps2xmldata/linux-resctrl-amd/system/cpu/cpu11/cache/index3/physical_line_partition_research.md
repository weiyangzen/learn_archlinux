# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/cache/index3/physical_line_partition

Source group: `group-030078-9789b732d5c8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/cache/index3/coherency_line_size`
- **Purpose:** Captures L3 cache coherency line size for CPU11’s `index3` cache entry in a sysfs fixture.
- **Important value:** `64` bytes cache line.
- **Dependencies:** Read by libvirt test input parsers that emulate `/sys/devices/system/cpu/.../cache/...`.
- **Integration role:** Helps capability code compute/emit cache geometry and validate expected XML output.
- **Risks:** Wrong line size would skew derived cache modeling (alignment/partition assumptions).
- **Study notes:** Matches common x86_64 cache line size.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/cache/index3/id`
- **Purpose:** Provides kernel cache ID for this cache object.
- **Important value:** `6`.
- **Dependencies:** Consumed as metadata in cache topology enumeration.
- **Integration role:** Distinguishes this cache instance from others in fixture topology.
- **Risks:** ID mismatch can break cache grouping logic in tests expecting stable topology.
- **Study notes:** ID is not cache level; it is an identifier for this cache node.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/cache/index3/level`
- **Purpose:** Declares cache hierarchy level.
- **Important value:** `3` (L3).
- **Dependencies:** Used with `type`, `size`, sharing fields to build last-level cache model.
- **Integration role:** Drives level-specific handling in capability conversion.
- **Risks:** Incorrect level could misclassify LLC vs private caches.
- **Study notes:** Consistent with large shared unified cache attributes in sibling files.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/cache/index3/number_of_sets`
- **Purpose:** Exposes cache set count.
- **Important value:** `16384`.
- **Dependencies:** Combined with line size and associativity for cache geometry validation.
- **Integration role:** Supports deterministic fixture realism for parser/tests.
- **Risks:** Internal inconsistency with other geometry files would reduce test credibility.
- **Study notes:** With `64` line size and `16` ways, implies `16384*64*16 = 16 MiB`, matching `size`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/cache/index3/physical_line_partition`
- **Purpose:** Reports physical line partitions per way.
- **Important value:** `1`.
- **Dependencies:** Used in cache geometry interpretation from sysfs semantics.
- **Integration role:** Completes Linux cacheinfo field set for this entry.
- **Risks:** Rarely changed field; bad value can distort derived capacity math.
- **Study notes:** `1` is typical on mainstream CPUs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important value:** `8-11,40-43`.
- **Dependencies:** Correlates with `shared_cpu_map`; consumed by topology/grouping logic.
- **Integration role:** Defines LLC sharing domain in fixture (8 logical CPUs).
- **Risks:** If inconsistent with map, tests may pass unrealistically or fail on strict checks.
- **Study notes:** Pattern suggests SMT pairs across two CPU number ranges.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of shared CPUs for this cache.
- **Important value:** `00000f00,00000f00`.
- **Dependencies:** Machine-parsed alternative to `shared_cpu_list`.
- **Integration role:** Enables mask-based topology reconstruction in code paths that use cpumaps.
- **Risks:** Endianness/format parsing bugs are common; fixture value helps cover that.
- **Study notes:** Appears consistent with CPUs 8-11 and 40-43.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/cache/index3/size`
- **Purpose:** Declares cache capacity string.
- **Important value:** `16384K` (16 MiB).
- **Dependencies:** Parsed with unit handling; cross-checked with geometry fields.
- **Integration role:** Key output-driving attribute for generated capability XML.
- **Risks:** Unit parsing (`K` vs KiB semantics) can cause subtle off-by-1024 issues.
- **Study notes:** Numerically consistent with sets/ways/line size in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/cache/index3/type`
- **Purpose:** Indicates cache type classification.
- **Important value:** `Unified`.
- **Dependencies:** Used alongside `level` to classify cache in capabilities.
- **Integration role:** Confirms L3 is combined I+D cache, affecting XML type fields.
- **Risks:** Wrong type could alter guest feature exposure logic in downstream interpretations.
- **Study notes:** Typical for modern L3 caches.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/cache/index3/uevent`
- **Purpose:** Placeholder for kernel uevent data in sysfs fixture.
- **Important value:** Empty file.
- **Dependencies:** Usually optional for cache capability parsing.
- **Integration role:** Ensures fixture mirrors real sysfs tree shape even when unused.
- **Risks:** If parser wrongly assumes non-empty content, empty fixture catches that.
- **Study notes:** Empty `uevent` is acceptable in many synthetic test trees.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu11/cache/index3/ways_of_associativity`
- **Purpose:** Provides associativity (ways) for this cache.
- **Important value:** `16`.
- **Dependencies:** Part of cache geometry with sets and line size.
- **Integration role:** Used for topology realism and potential validation math in tests.
- **Risks:** Geometry inconsistency would undermine fixture fidelity.
- **Study notes:** Together with other fields, forms a coherent 16 MiB L3 model.

