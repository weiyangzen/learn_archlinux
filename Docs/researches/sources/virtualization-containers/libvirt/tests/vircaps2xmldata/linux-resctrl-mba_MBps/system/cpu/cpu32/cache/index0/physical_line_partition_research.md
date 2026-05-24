# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index0/physical_line_partition

Source group: `group-030711-7148fd871d8e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index0/coherency_line_size`
- **Purpose:** Captures L1 data-cache coherency line size from sysfs for CPU32 in this fixture.
- **Important value:** `64` bytes, a core geometry input used with sets/ways to validate cache capacity math.
- **Dependencies:** Interpreted alongside `number_of_sets`, `ways_of_associativity`, and `physical_line_partition`.
- **Integration role:** Helps `vircaps2xml` test logic derive/verify cache details in generated capabilities XML.
- **Risks/study notes:** Unit is implicit (bytes). Parser bugs around unit assumptions can silently skew computed cache size.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index0/id`
- **Purpose:** Stores kernel cache ID for this cache index.
- **Important value:** `2` (opaque identifier from sysfs).
- **Dependencies:** Meaningful only in relation to other cache IDs and shared CPU metadata.
- **Integration role:** Can be used to correlate caches across CPUs when building topology/capabilities.
- **Risks/study notes:** ID is not guaranteed to be human-meaningful or contiguous; tests should treat it as data, not sequence logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index0/level`
- **Purpose:** Indicates cache hierarchy level.
- **Important value:** `1` (L1).
- **Dependencies:** Must be paired with `type` to distinguish L1D vs L1I behavior.
- **Integration role:** Drives XML hierarchy representation and cache grouping rules.
- **Risks/study notes:** Level parsing errors can misplace cache in topology and affect feature reporting.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index0/number_of_sets`
- **Purpose:** Provides number of cache sets.
- **Important value:** `64`.
- **Dependencies:** Combined with line size/ways/partition to compute capacity.
- **Integration role:** Supports consistency checks against `size` (`64*64*12*1 = 49152 bytes = 48K`).
- **Risks/study notes:** Numeric parsing must handle plain integers robustly; this field is critical for derived-size validation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index0/physical_line_partition`
- **Purpose:** Captures physical line partition factor in cache geometry.
- **Important value:** `1`.
- **Dependencies:** Multiplier in cache size formula with line size/sets/ways.
- **Integration role:** Ensures computed geometry matches reported `size`.
- **Risks/study notes:** Often `1`; easy to ignore, but omission can break correctness on systems where it differs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index0/shared_cpu_list`
- **Purpose:** Human-readable CPU list sharing this cache.
- **Important value:** `8,32`.
- **Dependencies:** Correlates with `shared_cpu_map` bitmap representation.
- **Integration role:** Used to model cache sharing boundaries (likely sibling threads/cores in topology).
- **Risks/study notes:** List parsing needs to support commas/ranges generally; fixture here is simple but parser should be general.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index0/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing the cache.
- **Important value:** `0001,00000100`.
- **Dependencies:** Alternate encoding of `shared_cpu_list`; both should agree.
- **Integration role:** Useful for low-level topology correlation where bitmap logic is used.
- **Risks/study notes:** Endianness/chunk-order interpretation is a common bug source; cross-check with list form is important.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index0/size`
- **Purpose:** Reported cache capacity string from sysfs.
- **Important value:** `48K`.
- **Dependencies:** Should align with computed size from geometry fields.
- **Integration role:** Directly serialized/compared in capability conversion tests.
- **Risks/study notes:** Unit suffix parsing (`K`) must be stable and normalized consistently.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index0/type`
- **Purpose:** Declares cache type.
- **Important value:** `Data` (L1 data cache).
- **Dependencies:** Interacts with `level` and sharing fields to classify cache nodes.
- **Integration role:** Affects XML typing and potentially scheduling/resource interpretation in higher layers.
- **Risks/study notes:** String matching should be case-safe and tolerant only where intended.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index0/uevent`
- **Purpose:** Placeholder for sysfs uevent metadata for this cache entry.
- **Important value:** Empty content.
- **Dependencies:** Typically optional for cache geometry/topology derivation.
- **Integration role:** Confirms test fixture includes empty optional files without breaking parsing.
- **Risks/study notes:** Parser must treat empty file as valid/ignorable, not as missing-data failure.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu32/cache/index0/ways_of_associativity`
- **Purpose:** Records cache associativity (number of ways).
- **Important value:** `12`.
- **Dependencies:** Core part of size derivation with line size/sets/partition.
- **Integration role:** Contributes to accurate cache model export in `vircaps2xml` test output.
- **Risks/study notes:** Non-power-of-two associativity values are valid; logic should avoid assumptions like `2^n` only.

