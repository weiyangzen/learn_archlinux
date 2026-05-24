# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/cache/index3/shared_cpu_list

Source group: `group-030959-319c120bb644`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/cache/index3/id`
- **Purpose**: Fixture value for cache ID of `cpu8` at cache `index3` in a libvirt test sysfs snapshot.
- **Important symbol/config**: `1` (cache instance identifier).
- **Dependencies**: Consumed by libvirt test code that parses Linux cache topology from sysfs-like files.
- **Integration role**: Helps group CPUs into the same physical cache domain during `vircaps2xml` capability generation.
- **Risks**: If ID semantics differ across kernels/architectures, tests may encode assumptions too tightly.
- **Study notes**: Compare with sibling CPUs’ `index3/id` to confirm expected cache-sharing groups.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/cache/index3/level`
- **Purpose**: Declares cache hierarchy level for this cache entry.
- **Important symbol/config**: `3` (L3 cache).
- **Dependencies**: Parser logic mapping level numbers to cache classes (L1/L2/L3).
- **Integration role**: Signals this entry is last-level-cache relevant for resctrl/CAT-style topology decisions.
- **Risks**: Mislabeling level would distort cache-domain modeling in generated capabilities.
- **Study notes**: Validate `index3` consistently represents L3 across all CPUs in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/cache/index3/shared_cpu_list`
- **Purpose**: Human-readable CPU list sharing this cache with `cpu8`.
- **Important symbol/config**: `6-11`.
- **Dependencies**: Range parser for Linux CPU list format.
- **Integration role**: Defines cache-sharing set used to build topology and allocation domains.
- **Risks**: Off-by-one/range parsing bugs can silently produce wrong CPU membership.
- **Study notes**: Cross-check against `shared_cpu_map` for consistency (`6-11` should map to bits 6..11).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/cache/index3/shared_cpu_map`
- **Purpose**: Bitmask form of CPUs sharing this cache.
- **Important symbol/config**: `fc0` (hex mask).
- **Dependencies**: Hex bitmask parser and CPU-bit ordering assumptions.
- **Integration role**: Machine-friendly equivalent of `shared_cpu_list`, often used for fast topology checks.
- **Risks**: Endianness/bit-order interpretation mistakes can cause mismatches vs list form.
- **Study notes**: `0xfc0` corresponds to CPUs 6–11 set; useful fixture for verifying parser equivalence between list/map inputs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/cache/index3/size`
- **Purpose**: Cache capacity fixture for this cache object.
- **Important symbol/config**: `15360K` (15 MiB).
- **Dependencies**: Size-string parser handling `K` suffix.
- **Integration role**: Feeds cache metadata in capability XML and potentially resctrl-related heuristics.
- **Risks**: Unit parsing ambiguity (decimal KB vs KiB conventions) if conversion logic is inconsistent.
- **Study notes**: Compare with other CPUs in same cache domain; size should generally be identical for shared L3.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/cache/index3/type`
- **Purpose**: Declares cache type.
- **Important symbol/config**: `Unified`.
- **Dependencies**: Enum/string mapping for cache type values from sysfs.
- **Integration role**: Indicates data+instruction unified cache, consistent with typical L3 behavior.
- **Risks**: Unexpected type strings on some kernels could break strict parsers/tests.
- **Study notes**: Verify parser normalizes known Linux values (`Data`, `Instruction`, `Unified`) without locale/case sensitivity issues.

