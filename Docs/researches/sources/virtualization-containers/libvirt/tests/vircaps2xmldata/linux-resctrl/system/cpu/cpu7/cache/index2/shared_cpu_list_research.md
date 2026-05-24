# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index2/shared_cpu_list

Source group: `group-030952-14541e67373c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index2/id`
- Purpose: Fixture value for sysfs `cache/index2/id` used by libvirt `vircaps2xmldata` tests that emulate Linux cache topology.
- Important symbol/config: `9` is the cache instance identifier for this cache object.
- Dependencies/integration: Interpreted together with sibling files in `cpu7/cache/index2/` (`level`, `type`, `size`, sharing fields) to build one coherent cache entry in capability parsing.
- Risks/study notes: As a scalar fixture, risk is mainly cross-file inconsistency (ID not matching expected sharing/domain patterns in test expectations).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index2/level`
- Purpose: Declares cache hierarchy level for the same emulated cache entry.
- Important symbol/config: `2` indicates an L2 cache level.
- Dependencies/integration: Must align with `type=Unified`, `size=256K`, and sharing metadata so parser output reflects an L2 unified cache for CPU7.
- Risks/study notes: Incorrect level would shift capability XML semantics (e.g., L1/L2/L3 mapping), causing fragile failures in topology-sensitive tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index2/shared_cpu_list`
- Purpose: Human-readable CPU sharing set for this cache in sysfs-style format.
- Important symbol/config: `7` means this cache is only shared with CPU 7 (effectively private to that logical CPU in fixture terms).
- Dependencies/integration: Should be consistent with `shared_cpu_map` bitmap and with the CPU directory (`cpu7`) being modeled.
- Risks/study notes: List/map mismatch is a key validation hazard; parsers may trust one format over the other depending on implementation.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index2/shared_cpu_map`
- Purpose: Bitmask form of the CPU sharing domain for the cache fixture.
- Important symbol/config: `080` encodes the CPU mask corresponding to CPU7 in kernel-style hexadecimal map formatting.
- Dependencies/integration: Paired with `shared_cpu_list=7`; both represent the same sharing scope and are consumed by topology parsing logic.
- Risks/study notes: Formatting/endianness assumptions around CPU maps are easy to mishandle; this value is useful for parser edge checks on mask decoding.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index2/size`
- Purpose: Provides cache capacity for this emulated cache node.
- Important symbol/config: `256K` sets the cache size string in kernel sysfs format.
- Dependencies/integration: Combined with `level=2` and `type=Unified` to produce the cache descriptor expected in generated capabilities XML.
- Risks/study notes: Unit parsing (`K`, numeric conversion) is a typical parser failure point; fixture helps ensure size normalization is handled correctly.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu7/cache/index2/type`
- Purpose: Declares cache kind for this cache entry in the test sysfs tree.
- Important symbol/config: `Unified` denotes combined instruction/data cache.
- Dependencies/integration: Must be interpreted with `level`, `size`, and sharing fields to form a complete cache model in `vircaps2xmldata` test output.
- Risks/study notes: Type taxonomy (`Data`/`Instruction`/`Unified`) affects XML classification; incorrect mapping would cause semantic regressions in capability reporting.

