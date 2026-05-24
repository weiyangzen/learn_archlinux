# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu5/cache/index2/shared_cpu_list

Source group: `group-030940-7eb11a5de771`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu5/cache/index2/id`
- **Purpose:** Mock sysfs cache identifier for CPU5 cache `index2`.
- **Important value:** `5` (cache ID).
- **Dependencies:** Interpreted alongside `level`, `type`, `size`, and sharing fields in the same directory.
- **Integration role:** Helps `vircaps2xml` tests validate cache-object identity in generated capabilities/resctrl-related output.
- **Risk:** If `id` is inconsistent with other cache entries, tests may encode impossible topology or fail unexpectedly.
- **Study note:** Treat as fixture data, not globally unique truth beyond this mocked tree.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu5/cache/index2/level`
- **Purpose:** Declares cache hierarchy level for this cache node.
- **Important value:** `2` (L2 cache).
- **Dependencies:** Must align with `size`/`type` and parser expectations for L2 entries.
- **Integration role:** Drives how libvirt classifies this cache in host capability modeling.
- **Risk:** Wrong level can mislabel cache tier and skew topology-derived behavior in tests.
- **Study note:** Compare with other `index*` entries to confirm realistic per-CPU hierarchy.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu5/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important value:** `5` (only CPU5 listed).
- **Dependencies:** Should match `shared_cpu_map` bitmask representation.
- **Integration role:** Validates parser handling of cache-sharing domains.
- **Risk:** List/map mismatch is a common fixture bug and can produce contradictory topology.
- **Study note:** Here it models a non-shared (single-CPU) cache scope in the test data.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu5/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important value:** `020` (hex-like mask with bit for CPU5 set).
- **Dependencies:** Must be consistent with `shared_cpu_list` (`5`).
- **Integration role:** Exercises code paths that parse cpumask format instead of list format.
- **Risk:** Formatting/endianness assumptions in tests can hide parser portability issues.
- **Study note:** Good target for cross-check tests: parsed map should round-trip to CPU list.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu5/cache/index2/size`
- **Purpose:** Cache capacity metadata for this cache node.
- **Important value:** `256K`.
- **Dependencies:** Interacts with `level=2` and `type=Unified` to represent an L2 unified cache profile.
- **Integration role:** Used in generated capability XML comparisons and cache reporting validation.
- **Risk:** Unit parsing (`K`) is easy to mishandle; inconsistent sizes can break deterministic golden outputs.
- **Study note:** Keep normalization rules (KiB vs KB) in mind when reviewing parser behavior.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu5/cache/index2/type`
- **Purpose:** Declares cache functional type.
- **Important value:** `Unified` (combined instruction/data cache).
- **Dependencies:** Meaningful only with `level` and `size`; also compared against other cache indices (e.g., L1i/L1d patterns elsewhere).
- **Integration role:** Verifies libvirt correctly maps Linux cache type strings into capability structures.
- **Risk:** String matching/casing differences can cause subtle parse regressions.
- **Study note:** In this fixture, `Unified` at L2 is a typical topology assumption and anchors expected XML semantics.

