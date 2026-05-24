# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/cache/index2/shared_cpu_list

Source group: `group-030958-ab6de35a081d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/cache/index2/id`
- **Purpose:** Fixture value for Linux sysfs cache identifier (`id`) for CPU8 cache `index2`.
- **Important symbol/config:** `10` (cache instance ID as exposed by kernel topology).
- **Dependencies:** Interpreted together with sibling files in the same cache directory (`level`, `type`, `size`, sharing fields).
- **Integration role:** Used by libvirt `vircaps2xmldata` test data to emulate host cache topology during capability/resctrl parsing.
- **Risks:** If inconsistent with sharing/type/level data, tests may model impossible topology and hide parser bugs.
- **Study notes:** `id` is not capacity; it is a topology label for correlating shared cache objects.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/cache/index2/level`
- **Purpose:** Declares cache hierarchy level for this cache entry.
- **Important symbol/config:** `2` (L2 cache).
- **Dependencies:** Must align with `size`, `type`, and `id` semantics for the same cache index.
- **Integration role:** Guides test-side reconstruction of cache hierarchy in libvirt capability XML generation.
- **Risks:** Wrong level can shift cache interpretation (e.g., L2 vs L3) and invalidate resctrl-related expectations.
- **Study notes:** `index2` is sysfs ordering, not guaranteed to equal cache level numerically; level file is authoritative.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing scope for this cache.
- **Important symbol/config:** `8` (only CPU8 listed as sharer).
- **Dependencies:** Should match bitmask encoding in `shared_cpu_map`.
- **Integration role:** Provides parser input for cache-sharing topology used in capability modeling.
- **Risks:** Divergence from `shared_cpu_map` creates contradictory fixture data and brittle tests.
- **Study notes:** Single-CPU list implies private (non-shared across cores/threads) cache behavior in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/cache/index2/shared_cpu_map`
- **Purpose:** Hex CPU mask form of cache-sharing scope.
- **Important symbol/config:** `100` (bitmask with CPU8 set).
- **Dependencies:** Must be consistent with `shared_cpu_list` (`8`).
- **Integration role:** Exercises parser handling of kernel-style CPU bitmap formats in addition to list format.
- **Risks:** Formatting/endianness misunderstandings in tests can mask real parser defects.
- **Study notes:** Here mask and list agree, giving a useful consistency check point for topology parsing logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/cache/index2/size`
- **Purpose:** Cache capacity for this cache object.
- **Important symbol/config:** `256K`.
- **Dependencies:** Interpreted with `level=2` and `type=Unified`.
- **Integration role:** Feeds capacity fields in generated capabilities/resctrl-related structures.
- **Risks:** Unit parsing (`K`) must be handled correctly; wrong normalization can skew capability output.
- **Study notes:** Value suggests a typical per-core L2-sized cache in fixture terms, but meaning is strictly whatever parser reads from sysfs text.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu8/cache/index2/type`
- **Purpose:** Declares cache functional type.
- **Important symbol/config:** `Unified` (combined instruction+data cache).
- **Dependencies:** Must be coherent with `level` and other cache entries for same CPU.
- **Integration role:** Affects how libvirt test logic classifies cache nodes in capability XML.
- **Risks:** Mis-typed cache kind (e.g., Data/Instruction vs Unified) can cause subtle capability mismatches.
- **Study notes:** Combined with `level=2`, this fixture describes a unified L2 cache object for CPU8.

