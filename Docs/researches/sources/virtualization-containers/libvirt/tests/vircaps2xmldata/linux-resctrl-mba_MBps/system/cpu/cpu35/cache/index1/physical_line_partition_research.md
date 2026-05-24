# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu35/cache/index1/physical_line_partition

Source group: `group-030733-07b2ef3f2bd9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `coherency_line_size` — `.../cpu35/cache/index1/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache attribute `coherency_line_size` used by libvirt capability-conversion tests.
- **Key config/symbol:** `64` (bytes implied by Linux cache sysfs convention).
- **Dependencies:** Interpreted together with `size`, `number_of_sets`, and `ways_of_associativity`.
- **Integration role:** Helps `vircaps2xml` test input model CPU cache geometry for this cache index.
- **Risks / study notes:** Unit is not encoded in file; parser must assume kernel sysfs semantics.

### `id` — `.../cpu35/cache/index1/id`
- **Purpose:** Cache instance identifier in the mock sysfs tree.
- **Key config/symbol:** `74`.
- **Dependencies:** Meaningful only relative to other cache `id` files in the same dataset.
- **Integration role:** Lets test code preserve/consume per-cache identity fields.
- **Risks / study notes:** `id` is platform-specific and not stable across machines; should not be overfit in generic logic.

### `level` — `.../cpu35/cache/index1/level`
- **Purpose:** Declares cache hierarchy level for this index.
- **Key config/symbol:** `1` (L1).
- **Dependencies:** Must be consistent with `type=Instruction` and expected L1 sizing.
- **Integration role:** Drives XML cache-level representation in capability output.
- **Risks / study notes:** Incorrect level would misclassify cache topology in generated capabilities.

### `number_of_sets` — `.../cpu35/cache/index1/number_of_sets`
- **Purpose:** Provides cache set count for geometry reconstruction.
- **Key config/symbol:** `64`.
- **Dependencies:** Combined with line size and associativity to sanity-check size.
- **Integration role:** Supports detailed cache descriptors in test conversion path.
- **Risks / study notes:** Cross-check: `64 sets * 8 ways * 64B = 32KiB`, matching `size=32K`.

### `physical_line_partition` — `.../cpu35/cache/index1/physical_line_partition`
- **Purpose:** Encodes physical line partitioning factor from sysfs.
- **Key config/symbol:** `1`.
- **Dependencies:** Used with other geometry fields when computing effective layout.
- **Integration role:** Preserves fidelity of Linux cache metadata in fixture-driven tests.
- **Risks / study notes:** Often constant on common CPUs; easy to ignore accidentally in parser code.

### `shared_cpu_list` — `.../cpu35/cache/index1/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing scope for this cache.
- **Key config/symbol:** `11,35`.
- **Dependencies:** Should align with `shared_cpu_map`.
- **Integration role:** Tests whether capability code captures per-cache sharing/topology relationships.
- **Risks / study notes:** List format parsing (ranges vs comma list) is a common edge case; here it is a two-CPU list.

### `shared_cpu_map` — `.../cpu35/cache/index1/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Key config/symbol:** `0008,00000800`.
- **Dependencies:** Must represent the same CPUs as `shared_cpu_list`.
- **Integration role:** Alternative topology encoding path that parsers may consume/prefer.
- **Risks / study notes:** Endianness/segment-order interpretation is error-prone; consistency checks against list form are valuable.

### `size` — `.../cpu35/cache/index1/size`
- **Purpose:** Cache capacity attribute for this cache index.
- **Key config/symbol:** `32K`.
- **Dependencies:** Should match computed size from sets/ways/line size.
- **Integration role:** Appears in generated host capability cache entries.
- **Risks / study notes:** String includes suffix (`K`), so parser must handle unitized values.

### `type` — `.../cpu35/cache/index1/type`
- **Purpose:** Declares cache type.
- **Key config/symbol:** `Instruction`.
- **Dependencies:** Interpreted with `level=1` to identify L1I cache.
- **Integration role:** Affects how cache nodes are labeled/classified in XML output.
- **Risks / study notes:** Type vocabulary is kernel-defined; parsers should avoid strict assumptions beyond known values.

### `uevent` — `.../cpu35/cache/index1/uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs fixture.
- **Key config/symbol:** Empty file.
- **Dependencies:** None apparent for cache geometry; presence may still be expected by directory walkers.
- **Integration role:** Ensures fixture resembles real sysfs structure even when no data is needed.
- **Risks / study notes:** Code that assumes non-empty content may fail; robust handling should treat empty as valid.

### `ways_of_associativity` — `.../cpu35/cache/index1/ways_of_associativity`
- **Purpose:** Specifies cache associativity.
- **Key config/symbol:** `8`.
- **Dependencies:** Used with `number_of_sets` and `coherency_line_size` to validate `size`.
- **Integration role:** Contributes to detailed cache capability reporting in tests.
- **Risks / study notes:** Some systems expose special values (e.g., fully associative markers); this fixture uses a standard numeric way count.

