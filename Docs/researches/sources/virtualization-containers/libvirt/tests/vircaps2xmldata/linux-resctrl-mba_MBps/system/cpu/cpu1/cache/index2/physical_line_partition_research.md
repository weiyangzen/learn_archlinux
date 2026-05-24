# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu1/cache/index2/physical_line_partition

Source group: `group-030538-ca570f073e1e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu1/cache/index2/coherency_line_size`
- **Purpose:** Captures cache line size for `cpu1` cache `index2` from Linux sysfs fixture data.
- **Important value:** `64` (bytes), a key granularity for cache/coherency modeling.
- **Dependencies:** Read by libvirt test logic that parses `/sys/devices/system/cpu/.../cache/index*/`.
- **Integration role:** Helps `vircaps2xml` reproduce host cache topology/capabilities in expected XML.
- **Risks:** Unit mismatch or parser assumptions (bytes vs KiB) can skew cache calculations.
- **Study notes:** Cross-check with `size`, `ways_of_associativity`, and `number_of_sets` for consistency.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu1/cache/index2/id`
- **Purpose:** Stores kernel-provided cache identifier for this cache object.
- **Important value:** `71` (opaque ID, mainly for distinguishing cache instances).
- **Dependencies:** Consumer code may map/cache-identify shared structures across CPUs.
- **Integration role:** Supports stable identity in synthetic sysfs test fixtures.
- **Risks:** Treating this as globally stable semantics (rather than opaque) can overfit tests.
- **Study notes:** Verify whether libvirt actually consumes `id` or only level/type/share maps.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu1/cache/index2/level`
- **Purpose:** Declares cache hierarchy level.
- **Important value:** `2` (L2 cache).
- **Dependencies:** Topology parsers branch behavior by cache level.
- **Integration role:** Ensures generated capability XML reflects correct L2 layer placement.
- **Risks:** Incorrect level would misclassify cache and distort NUMA/scheduling-related capability output.
- **Study notes:** Correlate with `type=Unified` and shared CPU data for realistic topology.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu1/cache/index2/number_of_sets`
- **Purpose:** Provides number of cache sets for associativity geometry.
- **Important value:** `2048`.
- **Dependencies:** Used with line size and associativity to derive nominal cache capacity.
- **Integration role:** Adds hardware-detail fidelity in fixtures.
- **Risks:** Parsing as string-only without numeric validation can hide malformed fixtures.
- **Study notes:** Geometry check: `2048 sets * 16 ways * 64 B = 2 MiB`, matching `size`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu1/cache/index2/physical_line_partition`
- **Purpose:** Encodes physical line partitioning factor from sysfs.
- **Important value:** `1` (no extra partitioning multiplier).
- **Dependencies:** Part of full cache geometry fields from kernel cacheinfo.
- **Integration role:** Completeness of cache metadata in test input.
- **Risks:** Often ignored by higher layers; silent omission may be acceptable but should be explicit.
- **Study notes:** Keep in mind when validating capacity formula on platforms where this differs from `1`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu1/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important value:** `1,25`.
- **Dependencies:** Topology parsers use shared CPU relationships for cache sharing/domain modeling.
- **Integration role:** Critical for representing SMT/core-sibling cache sharing in capabilities XML.
- **Risks:** List/map mismatch with `shared_cpu_map` could indicate inconsistent fixture data.
- **Study notes:** Suggest validating list-map equivalence during fixture maintenance.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu1/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important value:** `0000,02000002`.
- **Dependencies:** Some parsers prefer bitmask over list for machine processing.
- **Integration role:** Alternate representation to verify parser robustness across both encodings.
- **Risks:** Endianness/bit-order handling bugs can misidentify sharing peers.
- **Study notes:** Compare decoded mask against `shared_cpu_list` (`1,25`) for consistency.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu1/cache/index2/size`
- **Purpose:** Declares cache size string from sysfs.
- **Important value:** `2048K` (2 MiB).
- **Dependencies:** Unit-parsing logic (`K` suffix) in capability extraction.
- **Integration role:** Feeds capacity values in generated XML and validation comparisons.
- **Risks:** KiB vs KB interpretation differences can cause off-by-factor errors.
- **Study notes:** Confirms computed geometry from sets/ways/line size.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu1/cache/index2/type`
- **Purpose:** Cache type classification.
- **Important value:** `Unified`.
- **Dependencies:** Capability schema logic that distinguishes `Data`/`Instruction`/`Unified`.
- **Integration role:** Affects how cache entries are emitted and interpreted in topology output.
- **Risks:** Mis-typed value would alter semantic meaning of this cache level.
- **Study notes:** Combined with `level=2`, indicates unified L2 for CPUs `1` and `25`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu1/cache/index2/uevent`
- **Purpose:** Placeholder for kernel uevent metadata file in sysfs layout.
- **Important value:** Empty content.
- **Dependencies:** Usually not required for cache topology parsing; present for filesystem completeness.
- **Integration role:** Ensures fixture mirrors real sysfs directory structure even when fields are unused.
- **Risks:** Parsers that incorrectly require non-empty `uevent` may fail on valid data.
- **Study notes:** Good negative-case input for optional-file handling.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu1/cache/index2/ways_of_associativity`
- **Purpose:** Records cache associativity.
- **Important value:** `16` ways.
- **Dependencies:** Combined with sets/line size for geometry and plausibility checks.
- **Integration role:** Supports realistic cache model in vircaps test fixtures.
- **Risks:** Non-numeric or unexpected values (`0`, fully-associative markers) may need special handling.
- **Study notes:** With current fixture values, geometry is internally consistent with `size=2048K`.

