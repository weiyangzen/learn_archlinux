# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index2/physical_line_partition

Source group: `group-030839-9c8a5a05e443`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index2/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache metadata (`/sys/devices/system/cpu/.../cache/index2/coherency_line_size`) used by `vircaps2xml` test input.
- **Key configuration:** `64` bytes cache line size.
- **Dependencies:** Parsed together with other `index2/*` cache files in the same test dataset.
- **Integration role:** Contributes to derived cache geometry/capability modeling in libvirt host-caps conversion tests.
- **Risks:** Wrong unit assumptions (bytes vs bits) can skew computed cache characteristics.
- **Study notes:** 64B is typical x86 line size; validates parser handles plain integer text.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index2/id`
- **Purpose:** Stable cache identifier fixture for cache index 2 on CPU6.
- **Key configuration:** `10`.
- **Dependencies:** Correlated with `level`, `type`, and sharing fields to distinguish cache instances.
- **Integration role:** Helps test whether libvirt preserves cache identity when mapping topology.
- **Risks:** ID meaning is kernel/platform-specific; tests should avoid over-interpreting numeric ordering.
- **Study notes:** Treat as opaque identifier string/integer, not semantic rank.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index2/level`
- **Purpose:** Declares cache hierarchy level in fixture.
- **Key configuration:** `2` (L2).
- **Dependencies:** Interacts with `type`, `size`, associativity, and sharing to form L2 description.
- **Integration role:** Critical for correct XML cache-level emission in capability output.
- **Risks:** Level misread breaks topology (e.g., L2 vs L3 grouping).
- **Study notes:** Validate parser handles numeric level without extra formatting.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index2/number_of_sets`
- **Purpose:** Cache geometry fixture (set count).
- **Key configuration:** `2048` sets.
- **Dependencies:** Used with line size and associativity to cross-check/derive capacity.
- **Integration role:** Supports accurate cache parameter representation in generated capabilities.
- **Risks:** Integer parsing overflow unlikely here but must remain robust across larger values.
- **Study notes:** With 64B lines and 16-way, implies ~2 MiB (matches `size`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index2/physical_line_partition`
- **Purpose:** Sysfs cache partitioning attribute fixture.
- **Key configuration:** `1`.
- **Dependencies:** Part of cache geometry set with associativity/sets/line size.
- **Integration role:** Ensures parser tolerates and records lesser-used sysfs cache attributes.
- **Risks:** Often ignored by consumers; silently dropping it may be acceptable or a test-gap depending on expected XML schema.
- **Study notes:** `1` typically means no extra physical partitioning of lines.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing topology for this cache.
- **Key configuration:** `6,30`.
- **Dependencies:** Must align with `shared_cpu_map`.
- **Integration role:** Drives cache-sharing relationships in topology/capability interpretation.
- **Risks:** Parser bugs around list formats (ranges, commas) can mis-map sibling CPUs.
- **Study notes:** Indicates L2 shared by logical CPUs 6 and 30 (likely SMT pair).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of cache-sharing topology.
- **Key configuration:** `0000,40000040`.
- **Dependencies:** Should represent the same CPUs as `shared_cpu_list`.
- **Integration role:** Tests parser handling of multi-word hex CPU masks from sysfs.
- **Risks:** Endianness/word-order interpretation errors can invert CPU mapping.
- **Study notes:** Good candidate for consistency checks against parsed CPU list.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index2/size`
- **Purpose:** Cache capacity fixture string.
- **Key configuration:** `2048K` (2 MiB).
- **Dependencies:** Should be coherent with sets/ways/line size.
- **Integration role:** Exposed directly in capabilities and/or normalized internally.
- **Risks:** Unit parsing (`K` suffix) must be explicit; decimal vs binary interpretation can drift.
- **Study notes:** Here it matches computed geometry exactly, useful for validation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index2/type`
- **Purpose:** Cache functional type fixture.
- **Key configuration:** `Unified`.
- **Dependencies:** Combined with `level` to classify cache node semantics.
- **Integration role:** Affects emitted capability descriptors (instruction/data/unified).
- **Risks:** Case-sensitive parsing or enum mismatch can cause dropped/unknown type.
- **Study notes:** Unified L2 is common on modern x86 cores.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index2/uevent`
- **Purpose:** Placeholder for sysfs uevent metadata in fixture.
- **Key configuration:** Empty content.
- **Dependencies:** None functional for cache geometry; parser should tolerate empty file.
- **Integration role:** Validates robustness when optional sysfs nodes are blank.
- **Risks:** Code assuming non-empty uevent data may throw or mis-handle EOF.
- **Study notes:** Negative/edge-case coverage file.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu6/cache/index2/ways_of_associativity`
- **Purpose:** Associativity fixture for cache geometry.
- **Key configuration:** `16` ways.
- **Dependencies:** Works with `number_of_sets` and `coherency_line_size` to define capacity.
- **Integration role:** Used in capability normalization and geometry consistency checks.
- **Risks:** Misparsed associativity distorts capacity and can break cache comparison logic.
- **Study notes:** 16-way L2 with 2048 sets and 64B lines computes to 2 MiB, consistent with `size`.

