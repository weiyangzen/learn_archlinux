# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/cache/index3/physical_line_partition

Source group: `group-030064-f7feb48c9974`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/cache/index3/coherency_line_size`
- **Purpose:** Fixture value for Linux sysfs cacheinfo `coherency_line_size` at CPU1 L3 (`index3`).
- **Important value:** `64` bytes cache line.
- **Dependencies:** Kernel cacheinfo sysfs format; consumed by libvirt `vircaps2xml` test data reader.
- **Integration role:** Contributes to cache geometry/capability modeling in generated host CPU/caches XML.
- **Risks:** Wrong line size would skew derived cache math and capability reporting.
- **Study note:** Works with `number_of_sets`, `ways_of_associativity`, and `size` for consistency checks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/cache/index3/id`
- **Purpose:** Fixture for cache instance identifier.
- **Important value:** `0` (cache ID).
- **Dependencies:** Linux cacheinfo per-index schema.
- **Integration role:** Helps grouping/identity of shared cache objects across CPUs.
- **Risks:** Mis-set ID can break cache-sharing topology reconstruction.
- **Study note:** Cross-check with `shared_cpu_list/map` to ensure this ID is used consistently for all sharers.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/cache/index3/level`
- **Purpose:** Declares cache hierarchy level for this index.
- **Important value:** `3` (L3 cache).
- **Dependencies:** Kernel cache level conventions.
- **Integration role:** Drives placement of this cache in topology output.
- **Risks:** Incorrect level would misclassify LLC vs private caches.
- **Study note:** `index3` aligning to level 3 is expected in many Linux cacheinfo layouts.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/cache/index3/number_of_sets`
- **Purpose:** Provides set count for cache geometry.
- **Important value:** `16384`.
- **Dependencies:** Cacheinfo numeric parsing in test target code.
- **Integration role:** Used with line size/associativity/partition to verify reported cache capacity.
- **Risks:** Parsing or unit mismatch can invalidate derived size checks.
- **Study note:** Geometry check: `16384 sets * 64 * 16 * 1 = 16 MiB`, matches `size`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/cache/index3/physical_line_partition`
- **Purpose:** Captures physical line partition factor in cache geometry.
- **Important value:** `1`.
- **Dependencies:** Linux sysfs cache attribute availability.
- **Integration role:** Part of complete cache-capacity derivation.
- **Risks:** Often overlooked field; ignoring it can break correctness on non-`1` systems.
- **Study note:** Here it is neutral (`1`), simplifying size calculation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this L3 cache.
- **Important value:** `0-3,32-35`.
- **Dependencies:** Linux CPU-list formatting; parser must support ranges and comma groups.
- **Integration role:** Encodes LLC sharing domain for topology/capabilities output.
- **Risks:** Parser bugs around range syntax can corrupt NUMA/socket/cache-domain mapping.
- **Study note:** Indicates one shared LLC spanning two CPU ID ranges (likely SMT siblings across core groups).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important value:** `0000000f,0000000f`.
- **Dependencies:** Kernel cpumask string representation parser.
- **Integration role:** Machine-friendly equivalent of `shared_cpu_list`, useful for strict mask comparisons.
- **Risks:** Endianness/word-order interpretation mistakes can invert CPU membership.
- **Study note:** Should correspond exactly to `shared_cpu_list`; good target for cross-validation tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/cache/index3/size`
- **Purpose:** Reported cache capacity string.
- **Important value:** `16384K` (16 MiB).
- **Dependencies:** Unit-suffixed size parsing (`K`).
- **Integration role:** Directly emitted/compared in capability conversion tests.
- **Risks:** Unit conversion bugs (`K` vs KiB) can cause subtle mismatch failures.
- **Study note:** Consistent with derived geometry from sets/line-size/ways/partition.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/cache/index3/type`
- **Purpose:** Declares cache type classification.
- **Important value:** `Unified`.
- **Dependencies:** Linux cache type vocabulary (`Data`, `Instruction`, `Unified`).
- **Integration role:** Affects XML semantics for cache description.
- **Risks:** Mis-typing changes interpretation of cache usability and sharing.
- **Study note:** Unified is expected for L3 on mainstream x86 server/client CPUs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/cache/index3/uevent`
- **Purpose:** Placeholder for device uevent metadata in sysfs snapshot.
- **Important value:** empty content.
- **Dependencies:** File presence/emptiness handling in fixture consumer.
- **Integration role:** Ensures parser/test path tolerates empty optional sysfs attributes.
- **Risks:** Code that assumes non-empty text may fail or emit noisy warnings.
- **Study note:** Useful negative case for robust parsing behavior.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu1/cache/index3/ways_of_associativity`
- **Purpose:** Associativity degree of this cache.
- **Important value:** `16` ways.
- **Dependencies:** Integer parsing from sysfs.
- **Integration role:** Core geometry input for capacity and cache-characteristic reporting.
- **Risks:** If treated as direct-mapped/fully-associative sentinel incorrectly, output can be wrong.
- **Study note:** With provided sets and line size, confirms a 16 MiB 16-way LLC fixture.

