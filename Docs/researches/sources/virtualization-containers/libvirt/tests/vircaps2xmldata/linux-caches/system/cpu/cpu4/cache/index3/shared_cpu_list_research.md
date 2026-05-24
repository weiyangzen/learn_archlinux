# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/cache/index3/shared_cpu_list

Source group: `group-029885-02671cbb0c27`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/cache/index3/id`
- **Purpose:** Test fixture value for Linux sysfs cache `id` attribute at `cpu4/cache/index3`.
- **Important symbol/config:** `0` (cache instance identifier).
- **Dependencies:** Interpreted together with `level`, `type`, and sharing fields for cache-topology parsing.
- **Integration role:** Helps `vircaps2xml` tests validate stable cache identity handling when building host CPU/cache capability XML.
- **Risks:** If parser assumes nonzero/unique IDs per CPU without considering shared caches, topology output may be wrong.
- **Study note:** Compare how libvirt maps `id` vs `shared_cpu_*` when multiple CPUs reference the same LLC.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/cache/index3/level`
- **Purpose:** Fixture for cache hierarchy depth.
- **Important symbol/config:** `3` (L3 cache).
- **Dependencies:** Must align with `size` and `type` semantics for last-level cache representation.
- **Integration role:** Drives level-specific XML fields in generated capabilities.
- **Risks:** Off-by-one or architecture assumptions (e.g., nonstandard cache hierarchies) can misclassify cache level.
- **Study note:** Check whether tests cover CPUs lacking L3 or with additional levels (L4).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing set for this cache.
- **Important symbol/config:** `0-7` (cache shared by CPUs 0 through 7).
- **Dependencies:** Should match `shared_cpu_map` and per-CPU cache entries across the fixture tree.
- **Integration role:** Validates parsing of CPU-list formats and shared-cache grouping logic.
- **Risks:** Parser bugs around ranges/comma forms can fragment or over-merge cache groups.
- **Study note:** Useful anchor for asserting an 8-way shared LLC in expected XML.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of shared CPUs for the same cache.
- **Important symbol/config:** `ff` (hex mask for CPUs 0-7).
- **Dependencies:** Must be consistent with `shared_cpu_list=0-7`.
- **Integration role:** Ensures libvirt handles mask-based topology input correctly.
- **Risks:** Endianness/bit-order interpretation errors can invert or shift CPU membership.
- **Study note:** Cross-check parser precedence if both list and map are present.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/cache/index3/size`
- **Purpose:** Fixture for cache capacity.
- **Important symbol/config:** `8192K` (8 MiB).
- **Dependencies:** Parsed alongside `level=3`, `type=Unified`; unit parsing (`K`) is critical.
- **Integration role:** Feeds cache-size fields in capabilities XML and test expectations.
- **Risks:** Unit conversion/parsing regressions (`K` vs KiB assumptions) can produce wrong numeric output.
- **Study note:** Verify whether libvirt stores raw string or normalized bytes in intermediate structures.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/cache/index3/type`
- **Purpose:** Fixture for cache functional type.
- **Important symbol/config:** `Unified` (combined instruction/data cache).
- **Dependencies:** Combined with `level` to identify LLC characteristics.
- **Integration role:** Confirms type mapping into libvirt cache descriptors and XML.
- **Risks:** Incorrect enum/string mapping (e.g., Data/Instruction/Unified) can alter guest tuning decisions.
- **Study note:** Check adjacent fixtures for non-unified types to ensure branch coverage in tests.

