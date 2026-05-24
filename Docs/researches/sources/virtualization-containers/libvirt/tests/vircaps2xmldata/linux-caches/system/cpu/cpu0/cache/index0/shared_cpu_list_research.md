# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/cache/index0/shared_cpu_list

Source group: `group-029862-364c00e2e15c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/cache/index0/id`
- **Purpose:** Fixture value for Linux sysfs cache `id` at `cpu0/cache/index0` in libvirt `vircaps2xml` cache-topology tests.
- **Important symbol/config:** `0` (cache identifier).
- **Dependencies:** Interpreted together with sibling cache attributes (`level`, `type`, `size`, sharing fields).
- **Integration role:** Helps validate that libvirt’s capability parsing preserves cache identity fields from sysfs-like input.
- **Risks:** `id` semantics can vary by kernel/arch; tests may overfit to one platform’s numbering.
- **Study notes:** Compare with other `index*` fixtures to see whether IDs are unique per cache object or reused per level.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/cache/index0/level`
- **Purpose:** Supplies cache hierarchy level for the same test cache entry.
- **Important symbol/config:** `1` (L1 cache).
- **Dependencies:** Meaningful when combined with `type=Data` and `size=32K`.
- **Integration role:** Verifies libvirt outputs correct cache-level metadata in generated capabilities XML.
- **Risks:** Assumes canonical L1 numbering; unusual hardware layouts may differ.
- **Study notes:** Check expected XML to confirm level is rendered as integer and mapped to correct cache node.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/cache/index0/shared_cpu_list`
- **Purpose:** Encodes CPUs sharing this cache in list form.
- **Important symbol/config:** `0-1` (cache shared by CPU0 and CPU1).
- **Dependencies:** Should be consistent with `shared_cpu_map=03`.
- **Integration role:** Tests parser handling of CPU-sharing topology and range syntax.
- **Risks:** Parser bugs around ranges/comma sets could silently mis-map sharing domains.
- **Study notes:** Validate test coverage for non-contiguous lists (e.g., `0,2`) in other fixtures.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/cache/index0/shared_cpu_map`
- **Purpose:** Bitmask-style representation of cache sharing set.
- **Important symbol/config:** `03` (hex mask for CPUs 0 and 1).
- **Dependencies:** Must align with `shared_cpu_list` to avoid contradictory fixture data.
- **Integration role:** Exercises libvirt’s ability to parse map-format CPU masks from sysfs-like data.
- **Risks:** Hex/string normalization issues (`03` vs `3`, endian/width assumptions) can cause subtle mismatches.
- **Study notes:** Confirm whether libvirt prefers list or map when both are present and how conflicts are handled.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/cache/index0/size`
- **Purpose:** Provides cache capacity for this fixture entry.
- **Important symbol/config:** `32K`.
- **Dependencies:** Parsed with unit suffix; interpreted alongside level/type.
- **Integration role:** Validates size parsing and XML emission for cache descriptors.
- **Risks:** Unit parsing edge cases (`K`, `KB`, `KiB`) can break portability across kernel outputs.
- **Study notes:** Inspect related tests for larger units (`M`) and numeric conversion behavior.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-caches/system/cpu/cpu0/cache/index0/type`
- **Purpose:** Identifies cache kind.
- **Important symbol/config:** `Data` (data cache, not instruction/unified).
- **Dependencies:** Interacts with `level=1` to represent an L1D cache profile.
- **Integration role:** Ensures cache-type strings are mapped correctly into libvirt capabilities structures.
- **Risks:** Case/enum mapping errors (`Data` vs expected internal enum) may cause dropped or misclassified cache entries.
- **Study notes:** Check whether fixtures include `Instruction` and `Unified` for full enum-path validation.

