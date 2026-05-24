# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index0/shared_cpu_list

Source group: `group-029867-30cb87bdfb96`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index0/id`
- **Purpose:** Provides cache identifier for `cpu1/cache/index0` in a Linux sysfs-like test fixture.
- **Important symbol/config:** Value `0` (cache ID).
- **Dependencies:** Interpreted together with sibling cache attributes (`level`, `type`, `size`, sharing fields).
- **Integration role:** Input data for libvirt `vircaps2xml` test logic that reconstructs CPU cache topology/capabilities.
- **Risks:** Cache IDs can be non-unique across different scopes on some platforms; parser assumptions about global uniqueness could mis-model topology.
- **Study notes:** Verify how libvirt uses `id` (informational vs key field) when generating XML.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index0/level`
- **Purpose:** States cache hierarchy level for this cache entry.
- **Important symbol/config:** Value `1` (L1 cache).
- **Dependencies:** Must align with `type=Data` and expected L1 sizing/sharing behavior.
- **Integration role:** Drives XML cache level output and hierarchy correctness checks in test expectations.
- **Risks:** If level parsing is treated as string without numeric validation, ordering/comparisons may break.
- **Study notes:** Confirm whether libvirt merges instruction/data caches by level or keeps per-type entries.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index0/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing set for this cache.
- **Important symbol/config:** Value `0-1` (shared by CPUs 0 and 1).
- **Dependencies:** Should match `shared_cpu_map=03` bitmask and overall CPU topology fixture.
- **Integration role:** Helps test parser behavior for cache-sharing relationships and socket/core/thread exposure in capabilities XML.
- **Risks:** Range parsing edge cases (`0-1,4`, sparse lists) can cause incorrect sharing groups if not robust.
- **Study notes:** Cross-check which source libvirt prefers when both list and map are present.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index0/shared_cpu_map`
- **Purpose:** Bitmask-form CPU sharing set for this cache.
- **Important symbol/config:** Value `03` (hex mask indicating CPUs 0 and 1).
- **Dependencies:** Must be consistent with `shared_cpu_list`.
- **Integration role:** Exercises parsing of kernel-style CPU masks in capability discovery path.
- **Risks:** Endianness/word-order assumptions and hex-width normalization can produce wrong CPU set decoding.
- **Study notes:** Useful to validate normalization logic (e.g., leading zeros, multiword masks).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index0/size`
- **Purpose:** Declares cache capacity.
- **Important symbol/config:** Value `32K`.
- **Dependencies:** Interpreted with `level=1` and `type=Data`; unit parsing required (`K` suffix).
- **Integration role:** Feeds cache size fields in generated capabilities XML for regression testing.
- **Risks:** Unit-conversion bugs (`K` vs KiB assumptions) or string parsing failures could skew reported sizes.
- **Study notes:** Check whether output preserves original unit or converts to bytes.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu1/cache/index0/type`
- **Purpose:** Classifies cache kind.
- **Important symbol/config:** Value `Data` (data cache, not instruction/unified).
- **Dependencies:** Semantically tied to `level` and may coexist with separate instruction cache entries at same level.
- **Integration role:** Affects cache-type tags/attributes in libvirt capabilities XML.
- **Risks:** Case-sensitive parsing or unexpected kernel strings could misclassify caches.
- **Study notes:** Confirm accepted type vocabulary in parser (`Data`, `Instruction`, `Unified`) and fallback behavior.

