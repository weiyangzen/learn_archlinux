# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/cache/index2/physical_line_partition

Source group: `group-030469-ca3d8c3887b3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/cache/index2/coherency_line_size`
- **Purpose:** Mock sysfs cache attribute for CPU62 L2 (`index2`) line size.
- **Key value/config:** `64` bytes cache line.
- **Dependencies:** Interpreted with `number_of_sets`, `ways_of_associativity`, and `size`.
- **Integration role:** Feeds libvirt capability parsing logic that models cache geometry.
- **Risks / study notes:** Geometry consistency check passes (`64 * 2048 * 8 = 1,048,576` bytes = `1024K`); parser must treat this as integer bytes.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/cache/index2/id`
- **Purpose:** Cache identifier for this cache instance in sysfs fixture.
- **Key value/config:** `42`.
- **Dependencies:** Mostly paired with other `index2` files; ID can be used for correlation/dedup in parsers.
- **Integration role:** Helps validate stable cache identity handling in capability conversion.
- **Risks / study notes:** IDs are not guaranteed globally meaningful outside kernel exposure; tests should avoid overfitting semantics.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/cache/index2/level`
- **Purpose:** Declares cache hierarchy level.
- **Key value/config:** `2` (L2 cache).
- **Dependencies:** Must align with `type=Unified` and `size=1024K`.
- **Integration role:** Drives XML topology representation for per-level cache reporting.
- **Risks / study notes:** Off-by-one or string/int parsing mistakes would misclassify cache tier.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/cache/index2/number_of_sets`
- **Purpose:** Set count in cache geometry.
- **Key value/config:** `2048`.
- **Dependencies:** Combined with line size, associativity, and partition for effective capacity.
- **Integration role:** Supports computed cache characteristics during capability translation.
- **Risks / study notes:** Must parse as integer; geometry formula should remain internally consistent with `size`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/cache/index2/physical_line_partition`
- **Purpose:** Physical line partition factor from sysfs cache metadata.
- **Key value/config:** `1`.
- **Dependencies:** Multiplies into size computation with sets/ways/line size.
- **Integration role:** Ensures parser handles full kernel cache geometry fields, even when neutral.
- **Risks / study notes:** Easy to ignore because value is `1`; keep support to avoid regressions on non-1 systems.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing mask for this cache.
- **Key value/config:** `30,62`.
- **Dependencies:** Should correspond to `shared_cpu_map`.
- **Integration role:** Validates libvirt parsing of cache-sharing relationships across CPUs.
- **Risks / study notes:** Parser must handle list syntax robustly (ranges/commas in general, simple pair here).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Key value/config:** `40000000,40000000`.
- **Dependencies:** Alternate encoding of `shared_cpu_list`.
- **Integration role:** Exercises map decoding/normalization logic in capability extraction.
- **Risks / study notes:** Hex mask parsing and multi-word ordering are common bug points; cross-check against list form is useful.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/cache/index2/size`
- **Purpose:** Advertised cache capacity.
- **Key value/config:** `1024K`.
- **Dependencies:** Should equal computed geometry from sets/ways/line size/partition.
- **Integration role:** Serialized into resulting capabilities XML for cache sizing.
- **Risks / study notes:** Unit suffix parsing (`K`) must be handled consistently; confirm binary-vs-decimal expectations in parser/tests.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/cache/index2/type`
- **Purpose:** Cache usage classification.
- **Key value/config:** `Unified`.
- **Dependencies:** Interacts with `level` for semantic cache description.
- **Integration role:** Affects emitted cache type in host capability XML.
- **Risks / study notes:** String enum matching should be case-safe and tolerant only to expected kernel values.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/cache/index2/uevent`
- **Purpose:** Placeholder for sysfs uevent content in fixture.
- **Key value/config:** Empty file.
- **Dependencies:** None functionally in this sample.
- **Integration role:** Confirms tooling can traverse cache sysfs directories without requiring uevent payload.
- **Risks / study notes:** Code must not assume non-empty file content.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu62/cache/index2/ways_of_associativity`
- **Purpose:** Cache associativity field.
- **Key value/config:** `8` ways.
- **Dependencies:** Combined with sets/line size/partition for capacity validation.
- **Integration role:** Contributes to cache geometry fidelity in capability conversion tests.
- **Risks / study notes:** Associativity may vary or be special values on some systems; parser should avoid hardcoded assumptions.

