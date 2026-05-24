# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index3/shared_cpu_list

Source group: `group-029875-915e36e3dd75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index3/id`

- **Purpose:** Test fixture value for Linux sysfs cache identifier at `cpu2/cache/index3/id`.
- **Important symbol/config:** `0` (cache ID). In Linux cache topology, `id` is used to group CPUs sharing the same physical cache.
- **Dependencies:** Interpreted together with `level`, `type`, `shared_cpu_list`, `shared_cpu_map`, and `size` in the same `index3` directory.
- **Integration role:** Feeds libvirt `vircaps2xml` cache-topology parsing tests; helps verify cache-sharing aggregation logic.
- **Risks:** If parser assumes nonzero or globally unique IDs without scope handling, topology grouping can be wrong.
- **Study notes:** Confirm whether libvirt treats cache IDs as package-local vs system-global when generating capabilities XML.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index3/level`

- **Purpose:** Fixture for cache hierarchy level.
- **Important symbol/config:** `3` (L3 cache).
- **Dependencies:** Meaningful only with `type=Unified` and sharing metadata (`shared_cpu_*`), plus size.
- **Integration role:** Validates that `index3` is recognized as L3 and mapped correctly in output XML.
- **Risks:** Off-by-one/enum mapping bugs (string-to-int conversion, unknown level handling) could misclassify cache.
- **Study notes:** Check parser behavior when levels are sparse or when `indexN` directory name and `level` value disagree.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index3/shared_cpu_list`

- **Purpose:** Human-readable CPU sharing mask fixture.
- **Important symbol/config:** `0-7` (CPUs 0 through 7 share this cache).
- **Dependencies:** Should be consistent with `shared_cpu_map=ff` and `id=0`.
- **Integration role:** Tests list parsing/range expansion and cache-sharing topology export.
- **Risks:** Range parsing edge cases (`0-7`, comma lists, discontinuities) can produce incorrect CPU sets.
- **Study notes:** Verify precedence/fallback between `shared_cpu_list` and `shared_cpu_map` if one is malformed or missing.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index3/shared_cpu_map`

- **Purpose:** Hex bitmask form of cache-sharing CPUs.
- **Important symbol/config:** `ff` (binary `11111111`, CPUs 0–7 set).
- **Dependencies:** Expected to match `shared_cpu_list=0-7`.
- **Integration role:** Exercises bitmask parsing path used by libvirt when building CPU affinity/sharing sets.
- **Risks:** Endianness and bit-order interpretation bugs can invert or shift CPU membership.
- **Study notes:** Compare test coverage for maps larger than one byte and for non-contiguous masks.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index3/size`

- **Purpose:** Fixture for cache capacity parsing.
- **Important symbol/config:** `8192K` (8 MiB).
- **Dependencies:** Unit parsing (`K`) and association with `level=3`, `type=Unified`.
- **Integration role:** Confirms libvirt normalizes Linux sysfs size strings into internal numeric representation/XML fields.
- **Risks:** Unit conversion mistakes (`K` vs KiB assumptions), overflow on larger values, or string parsing failures.
- **Study notes:** Check whether parser accepts mixed-case units and whitespace variants.

## FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu2/cache/index3/type`

- **Purpose:** Fixture describing cache function/type.
- **Important symbol/config:** `Unified` (combined instruction + data cache).
- **Dependencies:** Interacts with `level` and size; may influence XML attributes for cache subtype.
- **Integration role:** Validates string-to-enum mapping for cache type in capability generation.
- **Risks:** Case-sensitivity or unexpected values (`Instruction`, `Data`, `Unified`) can break mapping.
- **Study notes:** Review handling of unknown cache type strings and whether tests cover graceful degradation.

