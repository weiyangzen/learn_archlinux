# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index1/physical_line_partition

Source group: `group-030712-a75abc0b4928`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index1/coherency_line_size`
- **Purpose:** Captures sysfs cache-line coherence granularity for `cpu32` cache `index1`.
- **Important value:** `64` (bytes), a standard x86 cache line size.
- **Integration role:** Used by libvirt test fixtures that emulate host cache topology input for capability-to-XML conversion.
- **Risks / study notes:** Unit interpretation is implicit (bytes from Linux sysfs). Parser assumptions about numeric-only content must hold.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index1/id`
- **Purpose:** Cache instance identifier from sysfs.
- **Important value:** `2`.
- **Integration role:** Helps distinguish cache objects when multiple caches exist at same level/type.
- **Risks / study notes:** ID uniqueness scope is kernel/sysfs-defined, not necessarily globally stable across machines.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index1/level`
- **Purpose:** Declares cache hierarchy level.
- **Important value:** `1` (L1).
- **Integration role:** Critical for generating correct cache hierarchy in libvirt capability XML.
- **Risks / study notes:** Mis-parsing level would distort topology and downstream scheduling assumptions.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index1/number_of_sets`
- **Purpose:** Exposes cache set count.
- **Important value:** `64`.
- **Integration role:** Along with line size/associativity/partitions, allows inferred cache geometry.
- **Risks / study notes:** String is numeric text; consumers should avoid locale/format pitfalls.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index1/physical_line_partition`
- **Purpose:** Reports physical line partition count.
- **Important value:** `1`.
- **Integration role:** Component of cache size/organization metadata in topology modeling.
- **Risks / study notes:** Often constant on common systems; code should still treat as variable input.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index1/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important value:** `8,32`.
- **Integration role:** Encodes cache-sharing relationship (likely SMT siblings) used in topology/capability reasoning.
- **Risks / study notes:** List format can include ranges on other systems; parsers must handle both commas and ranges.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index1/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important value:** `0001,00000100`.
- **Integration role:** Machine-friendly equivalent to `shared_cpu_list`; useful for cross-checking parser logic.
- **Risks / study notes:** Endianness/bit-order and multiword mask formatting are common parsing error sources.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index1/size`
- **Purpose:** Cache capacity string.
- **Important value:** `32K`.
- **Integration role:** Directly feeds cache size representation in generated capability data.
- **Risks / study notes:** Includes unit suffix; parser must support suffixed values (not plain integer bytes only).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index1/type`
- **Purpose:** Cache functional type.
- **Important value:** `Instruction`.
- **Integration role:** Distinguishes I-cache vs D-cache/unified at same level; essential for accurate model.
- **Risks / study notes:** String enum mapping must be strict but tolerant to kernel-provided capitalization variants if applicable.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index1/uevent`
- **Purpose:** Placeholder for kernel uevent metadata in sysfs cache directory.
- **Important value:** Empty content.
- **Integration role:** Presence mirrors real sysfs layout in fixture completeness, even when unused.
- **Risks / study notes:** Consumers should not assume non-empty; empty file must be handled gracefully.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index1/ways_of_associativity`
- **Purpose:** Cache associativity metadata.
- **Important value:** `8` (8-way).
- **Integration role:** Combined with sets/line size/partition to describe cache architecture in tests.
- **Risks / study notes:** Must be treated as data, not hardcoded; variation across CPUs is expected.

