# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index3/shared_cpu_list

Source group: `group-030965-a7a2dc87ada8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index3/id`
- **Purpose:** Fixture value for cache instance ID of `cpu9/cache/index3` in libvirt `vircaps2xmldata` test data.
- **Important symbol/config:** `1` (cache ID).
- **Dependencies:** Read together with sibling cache attributes (`level`, `type`, `size`, sharing files) to model one cache object.
- **Integration role:** Helps test libvirt’s sysfs cache-topology parsing and XML capability generation.
- **Risks:** If ID semantics differ across kernels/platforms, fixture portability can be limited.
- **Study note:** ID groups logical cache slices; not a CPU number.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index3/level`
- **Purpose:** Encodes cache hierarchy level for this cache entry.
- **Important symbol/config:** `3` (L3 cache level).
- **Dependencies:** Must align with `index3` data and `type/size/shared_*` to represent an L3 domain.
- **Integration role:** Validates that parser maps this cache to L3 in generated capabilities.
- **Risks:** Inconsistent level vs other attributes would create ambiguous topology in tests.
- **Study note:** `index3` name is kernel sysfs index; level confirms architectural layer.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing set for this cache.
- **Important symbol/config:** `6-11` (CPUs sharing this cache).
- **Dependencies:** Should match `shared_cpu_map` bitmask representation.
- **Integration role:** Exercises parser handling of CPU range list formatting.
- **Risks:** List/map mismatch can hide parser bugs or create false test failures.
- **Study note:** Indicates `cpu9` belongs to an L3 shared by six logical CPUs.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of cache-sharing CPUs.
- **Important symbol/config:** `fc0` (hex CPU mask).
- **Dependencies:** Must correspond to `shared_cpu_list` (`6-11`).
- **Integration role:** Tests parser support for sysfs mask format in capability extraction.
- **Risks:** Endianness/bit-order interpretation mistakes are a common parsing pitfall.
- **Study note:** `0xfc0` aligns with bits 6..11 set, matching the list file.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index3/size`
- **Purpose:** Cache capacity attribute for this cache object.
- **Important symbol/config:** `15360K` (15 MiB in KiB notation as exposed by sysfs).
- **Dependencies:** Interpreted with `level=3` and `type=Unified` for cache characterization.
- **Integration role:** Verifies unit/string parsing and propagation into generated XML.
- **Risks:** Unit parsing (`K`) assumptions can cause numeric conversion errors.
- **Study note:** Non-power-of-two-looking decimal KiB values are normal in sysfs fixtures.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu9/cache/index3/type`
- **Purpose:** Declares cache content type for this level.
- **Important symbol/config:** `Unified` (combined instruction/data cache).
- **Dependencies:** Complements `level` and `size` to fully describe cache capabilities.
- **Integration role:** Ensures libvirt emits correct cache type classification in capability XML.
- **Risks:** Type string casing/expected vocabulary mismatches can break strict parsers.
- **Study note:** For L3, `Unified` is typical and should align with topology expectations.

