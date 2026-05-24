# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/cache/index1/shared_cpu_list

Source group: `group-029883-3777702e89ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/cache/index1/id`
- **Purpose:** Fixture value for Linux sysfs cache `id` used by libvirt `vircaps2xml` cache-topology tests.
- **Important symbol/config:** `2` (cache identifier within this CPU’s cache entries).
- **Dependencies:** Interpreted together with sibling cache files (`level`, `type`, `size`, sharing fields) under the same `index1`.
- **Integration role:** Helps test stable parsing/serialization of per-cache identifiers into capabilities XML.
- **Risks:** If IDs are assumed globally unique (instead of per-context), test expectations may diverge from kernel behavior.
- **Study notes:** Confirm in parser code whether `id` is treated as optional, numeric, and scoped per CPU/cache index.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/cache/index1/level`
- **Purpose:** Fixture for cache hierarchy level.
- **Important symbol/config:** `1` (L1 cache).
- **Dependencies:** Must align with `type=Instruction` and `size=32K` for coherent L1I fixture data.
- **Integration role:** Validates cache-level mapping in generated capabilities XML.
- **Risks:** Off-by-one or string/int conversion issues in parser can mislabel cache tier.
- **Study notes:** Check whether libvirt normalizes level as integer and preserves ordering of cache indices.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/cache/index1/shared_cpu_list`
- **Purpose:** Fixture for human-readable CPU sharing set.
- **Important symbol/config:** `4-5` (cache shared by logical CPUs 4 and 5).
- **Dependencies:** Should correspond to `shared_cpu_map` bitmask representation.
- **Integration role:** Tests parser handling of range syntax and shared-cache topology export.
- **Risks:** Range parsing bugs (inclusive bounds, multi-range support) can break NUMA/topology fidelity.
- **Study notes:** Verify whether parser prefers list vs map when both exist and how conflicts are resolved.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/cache/index1/shared_cpu_map`
- **Purpose:** Fixture for bitmask-form CPU sharing set.
- **Important symbol/config:** `30` (hex sysfs-style CPU mask text; corresponds to CPUs 4–5 in this fixture context).
- **Dependencies:** Must stay consistent with `shared_cpu_list=4-5`.
- **Integration role:** Exercises alternate kernel representation for shared CPUs in capabilities parsing.
- **Risks:** Misinterpreting mask base/endianness/width can produce wrong CPU-sharing topology.
- **Study notes:** Inspect parser expectations for hex string normalization and multi-word masks.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/cache/index1/size`
- **Purpose:** Fixture for cache capacity string.
- **Important symbol/config:** `32K`.
- **Dependencies:** Semantically tied to L1 instruction cache entry (`level=1`, `type=Instruction`).
- **Integration role:** Validates size-unit parsing and XML emission formatting.
- **Risks:** Unit parsing ambiguity (`K` vs KiB) or integer conversion errors can skew reported cache sizes.
- **Study notes:** Confirm whether parser stores raw text or normalizes to bytes internally.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu4/cache/index1/type`
- **Purpose:** Fixture for cache kind/classification.
- **Important symbol/config:** `Instruction`.
- **Dependencies:** Combined with `level` and `size` to describe an L1I cache object.
- **Integration role:** Tests enum/string mapping from sysfs cache type to libvirt capability model.
- **Risks:** Case-sensitivity or unexpected kernel strings can cause parser fallback/misclassification.
- **Study notes:** Check accepted type vocabulary (`Data`, `Instruction`, `Unified`) and error handling for unknown values.

