# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu39/cache/index2/physical_line_partition

Source group: `group-030762-152abaf30671`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `coherency_line_size` (`.../cpu39/cache/index2/coherency_line_size`)
- **Purpose:** Encodes cache line size for CPU39 `index2` cache in the libvirt test sysfs snapshot.
- **Important value:** `64` bytes.
- **Dependencies / integration role:** Consumed by capability parsing logic that models cache geometry from Linux sysfs test fixtures.
- **Risks:** Parser/unit assumptions may hardcode 64-byte lines; portability issues if other fixtures use different line sizes.
- **Study notes:** Use with `number_of_sets`, `ways_of_associativity`, and `size` to validate internal consistency.

### `id` (`.../cpu39/cache/index2/id`)
- **Purpose:** Cache instance identifier within sysfs cache topology.
- **Important value:** `66`.
- **Dependencies / integration role:** Helps distinguish this cache object from other cache indices/instances during topology construction.
- **Risks:** Treating `id` as globally stable across hosts can be wrong; should be handled as snapshot-local metadata.
- **Study notes:** Compare with sibling CPU/cache fixture entries to understand ID uniqueness scope.

### `level` (`.../cpu39/cache/index2/level`)
- **Purpose:** Declares cache hierarchy level.
- **Important value:** `2` (L2).
- **Dependencies / integration role:** Drives XML/capability output classification of cache by level.
- **Risks:** Misclassification (e.g., string/int parsing bugs) can break generated cache topology.
- **Study notes:** Cross-check with `type=Unified` and sharing fields to infer L2 sharing behavior.

### `number_of_sets` (`.../cpu39/cache/index2/number_of_sets`)
- **Purpose:** Cache geometry parameter for set count.
- **Important value:** `2048`.
- **Dependencies / integration role:** Combined with line size and associativity in cache-capacity validation logic.
- **Risks:** Integer parsing/overflow edge cases in generic parsers (less likely here, but relevant across fixtures).
- **Study notes:** `2048 sets * 16 ways * 64B` matches `2048K` size.

### `physical_line_partition` (`.../cpu39/cache/index2/physical_line_partition`)
- **Purpose:** Reports physical line partitioning factor.
- **Important value:** `1`.
- **Dependencies / integration role:** Part of full Linux cache attribute surface; may be parsed even if not heavily used downstream.
- **Risks:** Ignoring this field may be fine now, but could matter for strict fidelity tests.
- **Study notes:** Value `1` indicates no extra partition factor in size math.

### `shared_cpu_list` (`.../cpu39/cache/index2/shared_cpu_list`)
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important value:** `15,39`.
- **Dependencies / integration role:** Used to infer shared-cache groups/topology relationships.
- **Risks:** Parser must support list/range formats across fixtures; this example is comma-separated discrete CPUs.
- **Study notes:** Indicates L2 is shared by two logical CPUs in this snapshot.

### `shared_cpu_map` (`.../cpu39/cache/index2/shared_cpu_map`)
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important value:** `0080,00008000`.
- **Dependencies / integration role:** Alternative to `shared_cpu_list`; useful for verifying parser handling of cpumask segments.
- **Risks:** Endianness/segment-order mistakes can map wrong CPUs.
- **Study notes:** Should correspond to CPUs `15` and `39`, matching `shared_cpu_list`.

### `size` (`.../cpu39/cache/index2/size`)
- **Purpose:** Declares cache capacity string as exposed by sysfs.
- **Important value:** `2048K`.
- **Dependencies / integration role:** Parsed into numeric capacity for capabilities/XML output.
- **Risks:** Unit parsing (`K`, `M`) inconsistencies can cause wrong cache sizes.
- **Study notes:** Geometry consistency check: 2 MiB aligns with sets/ways/line size fields.

### `type` (`.../cpu39/cache/index2/type`)
- **Purpose:** Cache type classification.
- **Important value:** `Unified`.
- **Dependencies / integration role:** Influences emitted cache descriptors (unified vs instruction/data).
- **Risks:** Case/enum handling bugs if parser expects strict token forms.
- **Study notes:** Unified L2 is common; verify handling of non-unified fixtures elsewhere.

### `uevent` (`.../cpu39/cache/index2/uevent`)
- **Purpose:** Placeholder for kernel uevent metadata in sysfs snapshot.
- **Important value:** empty content.
- **Dependencies / integration role:** Tests parser behavior when optional sysfs files are present but blank.
- **Risks:** Code that assumes non-empty file content may fail.
- **Study notes:** Good negative/edge case for robust file-read + trim logic.

### `ways_of_associativity` (`.../cpu39/cache/index2/ways_of_associativity`)
- **Purpose:** Cache associativity parameter.
- **Important value:** `16`.
- **Dependencies / integration role:** Core cache geometry input for capacity and topology interpretation.
- **Risks:** Special values used on some systems (e.g., fully associative markers) should be handled elsewhere.
- **Study notes:** Together with sets/line size confirms 2 MiB unified L2 for this cache object.

