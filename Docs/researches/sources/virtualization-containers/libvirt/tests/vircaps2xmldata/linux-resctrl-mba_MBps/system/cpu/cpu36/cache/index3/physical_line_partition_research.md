# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index3/physical_line_partition

Source group: `group-030742-842658034e18`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index3/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache metadata consumed by `vircaps2xmldata` tests.
- **Important symbol/config:** `64` bytes cache line size.
- **Dependencies:** Interpreted together with `number_of_sets`, `ways_of_associativity`, `size`, and `type` in the same `index3` directory.
- **Integration role:** Helps libvirt test cache-capability extraction for this CPU/cache index.
- **Risks/study notes:** Unit assumptions matter (bytes). Parser bugs can appear if code expects integers with suffixes or different line-size formats.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index3/id`
- **Purpose:** Cache identifier fixture for this cache instance.
- **Important symbol/config:** `0` (cache ID).
- **Dependencies:** Correlates with sibling topology files (`shared_cpu_list`, `shared_cpu_map`) for grouping.
- **Integration role:** Used to model cache-domain identity when generating capabilities XML.
- **Risks/study notes:** ID uniqueness is contextual; assuming global uniqueness across all indexes can be wrong.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index3/level`
- **Purpose:** Declares cache hierarchy level.
- **Important symbol/config:** `3` (L3).
- **Dependencies:** Must align with `type=Unified` and shared CPU domain files.
- **Integration role:** Drives hierarchy placement in parsed host cache topology.
- **Risks/study notes:** Hardcoding level semantics can break on unusual architectures/layouts.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index3/number_of_sets`
- **Purpose:** Provides cache geometry input.
- **Important symbol/config:** `32768` sets.
- **Dependencies:** Combined with line size, associativity, and partition to validate cache capacity.
- **Integration role:** Supports consistency checks and derived-size logic in capability parsing.
- **Risks/study notes:** Integer parsing/overflow edge cases in generic parsers; keep numeric type wide enough.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index3/physical_line_partition`
- **Purpose:** Exposes partition factor in cache geometry.
- **Important symbol/config:** `1`.
- **Dependencies:** Used with sets/line size/ways when reconstructing effective size.
- **Integration role:** Ensures parser handles the field even when neutral (`1`).
- **Risks/study notes:** Easy to ignore in implementations; doing so may fail on systems where value != 1.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index3/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing domain for this cache.
- **Important symbol/config:** `0,2,4,...,46` (24 logical CPUs, even-numbered).
- **Dependencies:** Should correspond to `shared_cpu_map` bitmask representation.
- **Integration role:** Validates CPU-to-cache affinity extraction in test XML generation.
- **Risks/study notes:** List parsing (commas, ranges in other fixtures) is a common failure point.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index3/shared_cpu_map`
- **Purpose:** Bitmask form of cache-sharing CPUs.
- **Important symbol/config:** `5555,55555555` (hex-style mask string format used by sysfs).
- **Dependencies:** Must map to `shared_cpu_list` and be interpreted with correct endianness/chunk order rules.
- **Integration role:** Exercises libvirt parser support for cpumap-formatted topology data.
- **Risks/study notes:** Mask decoding is error-prone (chunk separators, bit ordering, width assumptions).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index3/size`
- **Purpose:** Declared cache capacity fixture.
- **Important symbol/config:** `30720K`.
- **Dependencies:** Cross-checkable with geometry values (`32768 * 64 * 15 * 1 = 30 MiB`).
- **Integration role:** Output-facing cache size field for capability XML tests.
- **Risks/study notes:** Suffix handling (`K`) and KiB vs KB interpretation can cause subtle mismatches.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index3/type`
- **Purpose:** Declares cache content type.
- **Important symbol/config:** `Unified`.
- **Dependencies:** Interacts with `level` and cache-index semantics expected by parser.
- **Integration role:** Affects capability labeling (unified vs instruction/data split caches).
- **Risks/study notes:** String matching should be robust to case/variant differences across kernels.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index3/uevent`
- **Purpose:** Placeholder for sysfs uevent data in fixture tree.
- **Important symbol/config:** Empty content.
- **Dependencies:** None functionally for cache geometry; parser should tolerate missing/empty auxiliary files.
- **Integration role:** Confirms test environment includes realistic empty optional nodes.
- **Risks/study notes:** Code that assumes non-empty reads may fail; empty file handling should be explicit.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu36/cache/index3/ways_of_associativity`
- **Purpose:** Associativity parameter for cache geometry.
- **Important symbol/config:** `15` ways.
- **Dependencies:** Must reconcile with sets/line size/partition and reported `size`.
- **Integration role:** Critical input for derived-capacity and topology sanity checks in tests.
- **Risks/study notes:** Non-power-of-two values are valid; parsers must not assume powers of two.

