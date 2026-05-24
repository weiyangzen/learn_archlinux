# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu12/cache/index2/physical_line_partition

Source group: `group-030559-82f6a956d910`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu12/cache/index2/coherency_line_size`
- **Purpose:** Fixture value for Linux sysfs cache attribute `coherency_line_size` for `cpu12/index2`.
- **Important symbol/config:** `64` bytes line size.
- **Dependencies:** Consumed with `number_of_sets`, `ways_of_associativity`, and `size` to describe cache geometry.
- **Integration role:** Helps libvirt test parsing reproduce host cache details in capability XML generation.
- **Risks/study notes:** Inconsistent line size vs computed cache size would indicate broken fixture realism.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu12/cache/index2/id`
- **Purpose:** Cache ID fixture for this cache instance.
- **Important symbol/config:** `11` (kernel-provided cache identifier, not cache level).
- **Dependencies:** Interpreted alongside `level` and sharing metadata.
- **Integration role:** Lets parser distinguish/cache-group entries in topology.
- **Risks/study notes:** IDs are platform-specific; tests should treat as data, not stable semantic meaning.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu12/cache/index2/level`
- **Purpose:** Declares hierarchy level of this cache.
- **Important symbol/config:** `2` (L2 cache).
- **Dependencies:** Works with `type`, `size`, and sharing files to model topology.
- **Integration role:** Critical for correct L1/L2/L3 classification in generated capabilities.
- **Risks/study notes:** Mis-leveling causes wrong topology output even if geometry numbers look valid.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu12/cache/index2/number_of_sets`
- **Purpose:** Cache geometry component.
- **Important symbol/config:** `2048` sets.
- **Dependencies:** Combined with line size (`64`), associativity (`16`), partition (`1`) to validate total size.
- **Integration role:** Supports realistic cache characterization in parser tests.
- **Risks/study notes:** Geometry should satisfy `sets * ways * line * partition = size` (here matches 2 MiB).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu12/cache/index2/physical_line_partition`
- **Purpose:** Sysfs field for physical partitions per line.
- **Important symbol/config:** `1` (no extra partitioning factor).
- **Dependencies:** Used in cache size geometry math.
- **Integration role:** Keeps fixture aligned with kernel cacheinfo format expected by libvirt reader.
- **Risks/study notes:** Non-1 values are rare; parser robustness should not assume always 1.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu12/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing set for this cache.
- **Important symbol/config:** `12,36`.
- **Dependencies:** Must correspond with `shared_cpu_map`.
- **Integration role:** Encodes which logical CPUs share this L2; influences topology and NUMA/cache grouping logic.
- **Risks/study notes:** List/map mismatch is a high-value fixture integrity check.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu12/cache/index2/shared_cpu_map`
- **Purpose:** Bitmap form of cache-sharing CPUs.
- **Important symbol/config:** `0010,00001000` (kernel-style cpumap segments).
- **Dependencies:** Alternate representation of `shared_cpu_list`.
- **Integration role:** Exercises parser handling of cpumap formatting from sysfs.
- **Risks/study notes:** Endianness/segment interpretation bugs are common when converting cpumaps.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu12/cache/index2/size`
- **Purpose:** Declared cache capacity.
- **Important symbol/config:** `2048K` (2 MiB).
- **Dependencies:** Should match derived geometry from sets/ways/line/partition.
- **Integration role:** Directly emitted/used in capability modeling for cache reporting.
- **Risks/study notes:** Unit parsing (`K`) must be correct; decimal vs binary interpretation can introduce subtle drift.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu12/cache/index2/type`
- **Purpose:** Cache functional type.
- **Important symbol/config:** `Unified` (data+instruction unified cache).
- **Dependencies:** Interacts with `level` to identify L2 unified characteristics.
- **Integration role:** Affects capability semantics (unified vs data/instruction split caches).
- **Risks/study notes:** String handling should be case/format robust if future fixtures vary.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu12/cache/index2/uevent`
- **Purpose:** Placeholder for sysfs uevent content.
- **Important symbol/config:** Empty file.
- **Dependencies:** Usually optional for this test path.
- **Integration role:** Confirms parser/test flow does not require unrelated sysfs metadata.
- **Risks/study notes:** Parsers must tolerate empty optional files without warnings/errors.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu12/cache/index2/ways_of_associativity`
- **Purpose:** Associativity field in cache geometry.
- **Important symbol/config:** `16` ways.
- **Dependencies:** Used with sets/line/partition to derive size; consistent with `2048K`.
- **Integration role:** Validates libvirt’s ability to ingest associativity from sysfs fixtures.
- **Risks/study notes:** Some platforms expose special values (e.g., fully associative); parser should not hardcode typical numeric ranges.

