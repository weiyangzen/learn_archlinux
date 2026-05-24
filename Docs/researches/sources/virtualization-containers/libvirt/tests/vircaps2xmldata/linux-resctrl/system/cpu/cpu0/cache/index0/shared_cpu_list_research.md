# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/cache/index0/shared_cpu_list

Source group: `group-030896-4f25d4711780`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/cache/index0/id`

- **Purpose:** Fixture value for sysfs cache `id` of `cpu0/index0`; represents cache instance identifier.
- **Important symbol/config:** `0` (cache ID zero).
- **Dependencies:** Read together with sibling cache attributes (`level`, `type`, `size`, sharing fields) by libvirt test parsing logic.
- **Integration role:** Helps `vircaps2xml` tests verify cache topology extraction from a mocked Linux `/sys/devices/system/cpu/.../cache` tree.
- **Risks:** If changed inconsistently with sharing/map fields, test expectations may no longer reflect a coherent cache model.
- **Study notes:** In Linux cacheinfo, `id` is used to distinguish unique caches across CPUs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/cache/index0/level`

- **Purpose:** Declares cache hierarchy level for this cache index in test data.
- **Important symbol/config:** `1` (L1 cache).
- **Dependencies:** Interpreted with `type=Data` and `size=32K` to model an L1D entry.
- **Integration role:** Validates libvirt capability code correctly maps cache level metadata into XML output.
- **Risks:** Level/type mismatch could produce unrealistic topology and brittle tests.
- **Study notes:** `index0` commonly corresponds to L1 data cache in Linux sysfs layouts.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/cache/index0/shared_cpu_list`

- **Purpose:** Human-readable CPU list sharing this cache in fixture sysfs.
- **Important symbol/config:** `0` (only CPU0 shares it).
- **Dependencies:** Should align with `shared_cpu_map` bitmap and cache `id`.
- **Integration role:** Exercises parser handling of per-cache sharing scope (private vs shared caches).
- **Risks:** Divergence from `shared_cpu_map` can create ambiguous expected behavior in tests.
- **Study notes:** Single-CPU sharing indicates private cache (typical for L1D).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/cache/index0/shared_cpu_map`

- **Purpose:** Bitmap form of CPUs sharing this cache.
- **Important symbol/config:** `001` (bitmask selecting CPU0).
- **Dependencies:** Semantic twin of `shared_cpu_list`; parser may accept either/ both forms depending on implementation.
- **Integration role:** Ensures bitmap parsing path is covered in capability detection tests.
- **Risks:** Formatting/width assumptions (`001` vs `1`) may matter if parser is strict.
- **Study notes:** Linux often represents CPU masks as hex groups; this fixture uses a minimal string form for controlled test behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/cache/index0/size`

- **Purpose:** Capacity value for the mocked cache entry.
- **Important symbol/config:** `32K`.
- **Dependencies:** Coupled with `level=1` and `type=Data` to emulate a realistic L1D cache.
- **Integration role:** Used to confirm size parsing/normalization in generated capabilities XML.
- **Risks:** Unit parsing bugs (`K` suffix handling) can cause incorrect numeric conversion.
- **Study notes:** Keep unit suffixes consistent with kernel sysfs conventions to avoid parser edge cases.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu0/cache/index0/type`

- **Purpose:** Identifies functional cache type in fixture data.
- **Important symbol/config:** `Data` (data cache, not instruction/unified).
- **Dependencies:** Must be interpreted with `level` and `size` to classify the cache node.
- **Integration role:** Verifies libvirt distinguishes cache kinds when building host capability structures.
- **Risks:** Case/value sensitivity (`Data` vs other accepted strings) may affect parser behavior.
- **Study notes:** Linux cacheinfo commonly uses `Data`, `Instruction`, or `Unified`; this entry models L1D specifically.

