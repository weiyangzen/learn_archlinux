# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index1/shared_cpu_list

Source group: `group-030915-825b2703c934`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index1/id`
- **Purpose:** Fixture value for cache identifier in a fake sysfs tree used by libvirt `vircaps2xml` tests.
- **Important symbol/config:** `13` (cache ID). Numeric, plain text.
- **Dependencies:** Interpreted together with sibling files under `cache/index1` (`level`, `type`, `size`, sharing fields).
- **Integration role:** Helps libvirt reconstruct one cache object for CPU11 during capability parsing.
- **Risks:** Tests may overfit to specific ID values/order; real systems can expose different IDs.
- **Study notes:** Check how parser treats cache `id` stability/uniqueness across CPUs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index1/level`
- **Purpose:** Declares cache hierarchy level for this cache entry.
- **Important symbol/config:** `1` (L1 cache).
- **Dependencies:** Must be coherent with `type=Instruction` and `size=32K` to represent an L1I cache.
- **Integration role:** Drives XML capability fields related to cache topology level.
- **Risks:** If parser assumes fixed index→level mapping, mismatches could be hidden by this static fixture.
- **Study notes:** Confirm whether libvirt trusts `level` directly or infers from directory index.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index1/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing set for this cache.
- **Important symbol/config:** `11` (only CPU11 shares this cache).
- **Dependencies:** Should match bitmask in `shared_cpu_map` (`800`).
- **Integration role:** Used for cache-sharing/topology output in generated capabilities XML.
- **Risks:** Single-CPU sharing may not exercise SMT/shared-L1 scenarios; parser corner cases may be untested.
- **Study notes:** Compare with other CPUs’ `shared_cpu_list` to verify cross-file consistency expectations.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index1/shared_cpu_map`
- **Purpose:** Hex cpumask form of sharing set.
- **Important symbol/config:** `800` (bit 11 set).
- **Dependencies:** Must represent same CPU set as `shared_cpu_list=11`.
- **Integration role:** Validates parser handling of kernel-style cpumap text format (hex, no `0x`).
- **Risks:** Endianness/bit-order interpretation bugs are possible; fixture only checks one-bit case.
- **Study notes:** Useful anchor for verifying cpumask parsing logic (`0x800` ↔ CPU11).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index1/size`
- **Purpose:** Cache capacity value for this cache entry.
- **Important symbol/config:** `32K`.
- **Dependencies:** Combined with `level=1` and `type=Instruction` to model a typical L1I cache.
- **Integration role:** Exercises size-string parsing and XML serialization of cache size.
- **Risks:** Unit parsing (`K`) assumptions; lacks variants like `KiB`, `M`, or large values.
- **Study notes:** Check whether libvirt normalizes to bytes or preserves original unit formatting.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu11/cache/index1/type`
- **Purpose:** Cache class/type descriptor.
- **Important symbol/config:** `Instruction`.
- **Dependencies:** Semantically tied to `index1` entry and `level=1`; likely paired with a separate data/unified index elsewhere.
- **Integration role:** Determines cache-type field in parsed capability structures and output XML.
- **Risks:** Case/string matching fragility (`Instruction` vs other kernel strings) if parser is strict.
- **Study notes:** Verify accepted enum/string set in libvirt parser (`Instruction`, `Data`, `Unified`).

