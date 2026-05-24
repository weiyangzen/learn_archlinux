# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/cache/index2/shared_cpu_list

Source group: `group-029884-8fe2a5a0b210`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/cache/index2/id`
- **Purpose:** Fixture value for Linux sysfs cache `id` of `cpu4` `index2`.
- **Important symbol/config:** `2` (cache identifier used to correlate shared cache instances).
- **Dependencies:** Interpreted alongside sibling cache fields (`level`, `type`, `shared_cpu_*`, `size`) by libvirt test parsers.
- **Integration role:** Helps `vircaps2xml` tests verify cache-object grouping/matching logic.
- **Risks:** If `id` is inconsistent with other CPUs’ same cache, tests may misrepresent real topology behavior.
- **Study notes:** Compare with corresponding `cpu5/cache/index2/id` in the same fixture set.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/cache/index2/level`
- **Purpose:** Declares cache hierarchy level for this cache entry.
- **Important symbol/config:** `2` (L2 cache).
- **Dependencies:** Must align with index metadata and expected XML output schema for cache levels.
- **Integration role:** Drives `<cache level='2'>`-style capability rendering in conversion tests.
- **Risks:** Wrong level can silently validate incorrect hierarchy mapping.
- **Study notes:** Validate that `index2` is consistently used as L2 across this fixture tree.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing set for this cache.
- **Important symbol/config:** `4-5` (cache shared by logical CPUs 4 and 5).
- **Dependencies:** Should match `shared_cpu_map` bitmask and peer CPU fixture entries.
- **Integration role:** Tests parser handling of Linux list format/ranges for cache sharing.
- **Risks:** Drift vs map (`shared_cpu_map`) can hide parser bugs or create false failures.
- **Study notes:** This implies a pair-shared cache topology segment.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important symbol/config:** `30` (hex cpumask, bits for CPUs 4 and 5).
- **Dependencies:** Must be semantically equivalent to `shared_cpu_list`.
- **Integration role:** Exercises map-format parsing path in `vircaps2xml` tests.
- **Risks:** Misread radix/format can produce incorrect CPU affinity interpretation.
- **Study notes:** `0x30` consistency with `4-5` is a key integrity check in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/cache/index2/size`
- **Purpose:** Cache capacity fixture for this cache entry.
- **Important symbol/config:** `256K`.
- **Dependencies:** Parsed with unit handling (`K`) and combined with `level/type` in generated capabilities.
- **Integration role:** Validates size parsing and XML serialization of cache capacity.
- **Risks:** Unit parsing edge cases (`K` vs `KB`) can cause numeric mismatches.
- **Study notes:** Treat as L2 unified cache size for the CPU4/5 shared domain in this dataset.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/cache/index2/type`
- **Purpose:** Declares functional cache type.
- **Important symbol/config:** `Unified` (single cache for instruction+data).
- **Dependencies:** Consumed with `level` and `size` for capability model completeness.
- **Integration role:** Ensures conversion logic distinguishes unified vs instruction/data-specific caches.
- **Risks:** Type mislabeling can alter guest-visible topology semantics in downstream interpretations.
- **Study notes:** Unified + L2 + shared CPUs 4-5 indicates a typical core-pair/SMT-neighbor shared cache fixture pattern.

