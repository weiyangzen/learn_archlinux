# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/cache/index0/physical_line_partition

Source group: `group-030858-7bb5b8d02e68`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/cache/index0/coherency_line_size`
- **Purpose:** Captures cache line size for `cpu9` `index0` in the sysfs-based test fixture.
- **Important value:** `64` (bytes), the coherence granularity.
- **Dependencies:** Consumed with `number_of_sets`, `ways_of_associativity`, and `size` for consistency checks.
- **Integration role:** Feeds `vircaps2xml` cache topology/capability synthesis.
- **Risks:** Unit confusion (bytes vs KiB) can break derived cache math.
- **Study note:** `64B` aligns with common x86 cache-line assumptions used by low-level tooling.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/cache/index0/id`
- **Purpose:** Provides kernel cache object identifier for this cache instance.
- **Important value:** `68`.
- **Dependencies:** Interpreted alongside sharing fields (`shared_cpu_list`, `shared_cpu_map`).
- **Integration role:** Helps distinguish cache instances when building per-CPU cache XML.
- **Risks:** Treating `id` as globally stable across hosts/kernels can cause brittle tests.
- **Study note:** In fixtures, `id` is mainly structural metadata, not a portable semantic key.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/cache/index0/level`
- **Purpose:** Declares cache hierarchy depth.
- **Important value:** `1` (L1).
- **Dependencies:** Must match `type=Data` and expected L1 sizing/associativity profile.
- **Integration role:** Drives XML `<cache level='...'>` placement and hierarchy ordering.
- **Risks:** Misread level values can invert cache hierarchy in generated capabilities.
- **Study note:** This entry indicates `index0` is an L1 cache node for `cpu9`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/cache/index0/number_of_sets`
- **Purpose:** Stores number of cache sets.
- **Important value:** `64`.
- **Dependencies:** Combined with line size, associativity, and partition count.
- **Integration role:** Enables validation of effective cache size from primitive parameters.
- **Risks:** Parser coercion issues (string/int) may silently skew computed size.
- **Study note:** With provided values, derived size is `64 * 64 * 12 * 1 = 49152` bytes.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/cache/index0/physical_line_partition`
- **Purpose:** Indicates physical line partitioning factor.
- **Important value:** `1` (no extra partition multiplier).
- **Dependencies:** Part of size derivation tuple (`sets * line * ways * partition`).
- **Integration role:** Preserves sysfs fidelity in capability conversion tests.
- **Risks:** Ignoring this field is usually harmless here (`1`) but unsafe for generalized parsers.
- **Study note:** Useful to keep parser logic generic even when fixture value is neutral.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/cache/index0/shared_cpu_list`
- **Purpose:** Human-readable list of CPUs sharing this cache.
- **Important value:** `9,33`.
- **Dependencies:** Should agree with `shared_cpu_map`.
- **Integration role:** Determines cache sharing topology in generated host capabilities.
- **Risks:** If list/map diverge, topology inference can become inconsistent.
- **Study note:** Suggests this L1D is shared between two logical CPUs (likely SMT siblings).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/cache/index0/shared_cpu_map`
- **Purpose:** Bitmap form of CPUs sharing the cache.
- **Important value:** `0002,00000200`.
- **Dependencies:** Cross-check target with `shared_cpu_list=9,33`.
- **Integration role:** Machine-friendly topology source for parsers favoring bitmasks.
- **Risks:** Endianness/word-order parsing bugs are common with CPU maps.
- **Study note:** Keep both list and map in validation paths to catch decode errors.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/cache/index0/size`
- **Purpose:** Declares total cache capacity string.
- **Important value:** `48K`.
- **Dependencies:** Should equal derived value from sets/ways/line/partition.
- **Integration role:** Direct value for XML emission; also a sanity check target.
- **Risks:** `K` suffix interpretation (`1000` vs `1024`) can cause mismatches.
- **Study note:** Here it matches 48 KiB (`49152` bytes), consistent with other fields.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/cache/index0/type`
- **Purpose:** Specifies cache function class.
- **Important value:** `Data`.
- **Dependencies:** Interacts with `level` and sibling cache entries (e.g., instruction/unified at other indexes).
- **Integration role:** Influences XML cache `type` and consumer interpretation.
- **Risks:** Case/enum mapping errors (`Data` vs internal constants) can break parsing.
- **Study note:** Confirms this node is L1D, not instruction or unified cache.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/cache/index0/uevent`
- **Purpose:** Placeholder for kernel uevent metadata file in sysfs tree.
- **Important value:** Empty content.
- **Dependencies:** None functionally for cache geometry/topology parsing.
- **Integration role:** Ensures fixture mirrors real sysfs layout completeness.
- **Risks:** Parsers that assume non-empty text may mishandle blank files.
- **Study note:** Treat as optional/ignorable unless code explicitly parses `uevent`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu9/cache/index0/ways_of_associativity`
- **Purpose:** Provides cache associativity (number of ways).
- **Important value:** `12`.
- **Dependencies:** Combined with sets/line/partition for size validation.
- **Integration role:** Captures detailed cache geometry for capability reporting.
- **Risks:** Non-power-of-two associativity can expose parser assumptions.
- **Study note:** `12-way` with `64` sets and `64B` lines is consistent with `48K` L1D in this fixture.

