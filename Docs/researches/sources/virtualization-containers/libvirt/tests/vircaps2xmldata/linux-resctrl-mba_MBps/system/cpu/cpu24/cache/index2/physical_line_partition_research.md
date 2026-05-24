# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/cache/index2/physical_line_partition

Source group: `group-030650-5ed4b26d423e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/cache/index2/coherency_line_size`
- **Purpose:** Captures L2 cache line size for CPU24 in the sysfs fixture.
- **Key value:** `64` bytes.
- **Dependencies/integration:** Consumed with `number_of_sets`, `ways_of_associativity`, and `size` by libvirt capability parsing tests.
- **Risk:** Unit assumptions (bytes) are implicit; parser bugs could mis-handle non-64B platforms.
- **Study note:** This value is consistent with common x86 cache geometry.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/cache/index2/id`
- **Purpose:** Cache instance identifier within this CPU cache index entry.
- **Key value:** `0`.
- **Dependencies/integration:** Interpreted alongside `level=2` and shared topology files to group logical CPUs by cache.
- **Risk:** `id` semantics vary by kernel/arch; tests tied to this snapshot may not generalize.
- **Study note:** Low numeric IDs are typical in sysfs cache descriptors.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/cache/index2/level`
- **Purpose:** Defines cache hierarchy level for `index2`.
- **Key value:** `2` (L2).
- **Dependencies/integration:** Drives capability XML hierarchy generation in `vircaps2xml` tests.
- **Risk:** Mislabeling level would produce wrong topology in output XML and break resctrl-related assumptions.
- **Study note:** Confirms `index2` here maps to L2 (not necessarily universal across systems).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/cache/index2/number_of_sets`
- **Purpose:** Number of cache sets in this cache instance.
- **Key value:** `2048`.
- **Dependencies/integration:** Used with line size and associativity to validate cache capacity math.
- **Risk:** If parser treats as string only and skips numeric interpretation, consistency checks may be missed.
- **Study note:** `2048 * 64 * 16 = 2,097,152` bytes, matching `size=2048K`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/cache/index2/physical_line_partition`
- **Purpose:** Indicates physical line partition count for the cache.
- **Key value:** `1`.
- **Dependencies/integration:** Part of complete cache descriptor consumed by sysfs parsing logic.
- **Risk:** Rarely-changing field may be under-tested; non-`1` platforms could expose parser edge cases.
- **Study note:** Value `1` implies no extra partitioning of cache lines.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable list of CPUs sharing this cache.
- **Key value:** `0,24`.
- **Dependencies/integration:** Cross-checks with `shared_cpu_map`; informs topology relationships in capabilities XML.
- **Risk:** Parser must handle list/range formats robustly (`0,24` vs `0-1,24-25` etc.).
- **Study note:** Suggests hyperthread siblings (CPU0 and CPU24) share this L2 in the fixture model.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing the cache.
- **Key value:** `0000,01000001`.
- **Dependencies/integration:** Must stay consistent with `shared_cpu_list`; both represent same topology.
- **Risk:** Bit ordering/endianness parsing mistakes are a common failure mode.
- **Study note:** Encodes the same sharing relation as list form, used to test mask parsing paths.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/cache/index2/size`
- **Purpose:** Reported cache capacity string.
- **Key value:** `2048K`.
- **Dependencies/integration:** Parsed into XML cache size fields; should align with geometric fields.
- **Risk:** Suffix parsing (`K`, `M`) can be error-prone if parser expects strict format.
- **Study note:** Capacity matches computed geometry from sets/line/ways.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/cache/index2/type`
- **Purpose:** Cache type classification.
- **Key value:** `Unified`.
- **Dependencies/integration:** Affects emitted cache-type metadata in capabilities output.
- **Risk:** Enum/string mapping bugs (Instruction/Data/Unified) can cause subtle XML mismatches.
- **Study note:** Unified L2 is typical; useful for validating type normalization.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/cache/index2/uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs snapshot.
- **Key value:** empty.
- **Dependencies/integration:** Presence of empty file tests parser tolerance for optional/unused fields.
- **Risk:** Parsers that assume non-empty content may fail unexpectedly.
- **Study note:** Empty `uevent` appears intentional in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu24/cache/index2/ways_of_associativity`
- **Purpose:** Associativity (ways) of the cache.
- **Key value:** `16`.
- **Dependencies/integration:** Used with sets and line size for capacity/topology validation.
- **Risk:** Non-power-of-two or fully-associative edge values might not be equally covered by this fixture.
- **Study note:** 16-way associativity is consistent with `size=2048K` for this L2 snapshot.

