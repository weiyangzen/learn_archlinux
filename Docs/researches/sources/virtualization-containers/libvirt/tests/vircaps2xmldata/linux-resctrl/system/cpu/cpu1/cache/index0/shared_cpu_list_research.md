# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index0/shared_cpu_list

Source group: `group-030902-d5bc2fde0bb5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index0/id`
- **Purpose:** Fixture value for Linux sysfs cache ID (`id`) for `cpu1` `index0` in libvirt capability/resctrl test data.
- **Important symbol/config:** Value is `1`, indicating cache object identifier used by parsers.
- **Dependencies:** Read alongside sibling cache attributes (`level`, `type`, `size`, sharing fields) in the same directory.
- **Integration role:** Helps `vircaps2xml` test logic reconstruct/cache-topology metadata from mocked sysfs.
- **Risks:** If ID semantics differ across kernels/architectures, hardcoded value may overfit this fixture.
- **Study notes:** Check whether libvirt treats cache `id` as globally unique or only unique within a CPU/index scope.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index0/level`
- **Purpose:** Fixture for cache hierarchy level.
- **Important symbol/config:** Value `1` denotes L1 cache.
- **Dependencies:** Interpreted with `type=Data` and `size=32K` to model an L1D cache.
- **Integration role:** Drives XML capability output that includes cache level classification.
- **Risks:** Level interpretation is numeric and kernel-provided; parser must avoid assuming fixed level count.
- **Study notes:** Confirm test expectations distinguish L1I vs L1D primarily through `type`, not `level`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index0/shared_cpu_list`
- **Purpose:** Fixture for human-readable CPU-sharing list of this cache.
- **Important symbol/config:** Value `1` means only CPU1 shares this cache.
- **Dependencies:** Should be consistent with `shared_cpu_map`.
- **Integration role:** Used to validate topology/share-set extraction in capability generation.
- **Risks:** Formatting of CPU lists can vary (`1`, `0-3`, comma ranges); parser robustness is critical.
- **Study notes:** Useful edge case for per-core-private cache behavior.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index0/shared_cpu_map`
- **Purpose:** Fixture for bitmask form of cache-sharing CPUs.
- **Important symbol/config:** Value `002` (hex-style mask text) corresponds to CPU1 bit set.
- **Dependencies:** Must align logically with `shared_cpu_list=1`.
- **Integration role:** Tests code paths that parse cpumap masks instead of list strings.
- **Risks:** Endianness/bit-order and width-padding handling can cause subtle parsing bugs.
- **Study notes:** Compare parser behavior when both list and map are present; identify precedence rules.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index0/size`
- **Purpose:** Fixture for cache capacity.
- **Important symbol/config:** Value `32K`.
- **Dependencies:** Coupled with `level` and `type` to characterize cache node.
- **Integration role:** Feeds cache-size fields in generated capabilities XML.
- **Risks:** Unit parsing (`K`, `M`) must be strict and normalized; malformed units can break conversion.
- **Study notes:** Verify whether libvirt stores raw string vs normalized bytes in intermediate structures.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu1/cache/index0/type`
- **Purpose:** Fixture for cache type classification.
- **Important symbol/config:** Value `Data` indicates data cache (not instruction/unified).
- **Dependencies:** Interacts with `level=1` to represent L1 data cache specifically.
- **Integration role:** Influences XML cache-type tags and topology semantics consumed by higher-level tooling.
- **Risks:** Type vocabulary is kernel-defined; unexpected strings may require fallback handling.
- **Study notes:** Validate mapping table in parser for `Data`, `Instruction`, and `Unified` cases.

