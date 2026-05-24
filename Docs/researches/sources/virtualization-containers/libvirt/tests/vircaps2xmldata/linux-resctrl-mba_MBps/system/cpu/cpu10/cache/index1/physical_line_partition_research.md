# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index1/physical_line_partition

Source group: `group-030544-0bcaa1ca7d8f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index1/coherency_line_size`
- **Purpose:** Fixture value for cache line size of `cpu10/cache/index1`.
- **Important symbol/config:** `64` (bytes), typical L1 cache line granularity.
- **Dependencies:** Interpreted with sibling cache geometry files (`number_of_sets`, `ways_of_associativity`, `size`).
- **Integration role:** Used by libvirt `vircaps2xml` test input mirroring Linux sysfs cache metadata.
- **Risks:** Parser/unit assumptions may break if line size units or formatting differ across kernels.
- **Study notes:** Cross-check math with siblings: `64B * 64 sets * 8 ways = 32KiB` (matches `size`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index1/id`
- **Purpose:** Cache identifier fixture for this cache index.
- **Important symbol/config:** `8` (cache ID shared across CPUs in same cache domain).
- **Dependencies:** Meaningful with `shared_cpu_list`/`shared_cpu_map`.
- **Integration role:** Helps validate topology grouping when converting host capabilities to XML.
- **Risks:** ID semantics can be platform-specific; tests may overfit one kernel/hardware snapshot.
- **Study notes:** Treat as opaque identifier, not guaranteed sequential per core/index.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index1/level`
- **Purpose:** Declares cache hierarchy level.
- **Important symbol/config:** `1` (L1 cache).
- **Dependencies:** Interpreted together with `type` (`Instruction`) and `size`.
- **Integration role:** Verifies that vircaps conversion preserves per-level cache details.
- **Risks:** If test logic assumes unified L1, split I/D caches may expose edge cases.
- **Study notes:** This entry appears to be L1I specifically (from `type=Instruction`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index1/number_of_sets`
- **Purpose:** Cache geometry component for total capacity calculation.
- **Important symbol/config:** `64` sets.
- **Dependencies:** Must align with `coherency_line_size`, `ways_of_associativity`, and `size`.
- **Integration role:** Input for cache-capacity/structure representation in test conversion.
- **Risks:** Geometry mismatch across sibling files can silently invalidate fixture realism.
- **Study notes:** Current value is internally consistent with `32K` total size.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index1/physical_line_partition`
- **Purpose:** Reports physical line partitioning factor from sysfs cache metadata.
- **Important symbol/config:** `1` (no additional partitioning beyond one line unit).
- **Dependencies:** Related to cache allocation semantics; consumed with other geometry fields.
- **Integration role:** Preserves fidelity of Linux cache attributes in the fixture.
- **Risks:** Rarely-used field; parser regressions may go unnoticed without explicit assertions.
- **Study notes:** Value `1` is common; good candidate for edge-case expansion in future tests.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index1/shared_cpu_list`
- **Purpose:** Human-readable CPU-sharing topology for this cache.
- **Important symbol/config:** `10,34` indicates cache shared by logical CPUs 10 and 34.
- **Dependencies:** Should correspond to bitmask in `shared_cpu_map`.
- **Integration role:** Validates that CPU affinity/topology data is parsed and mapped correctly.
- **Risks:** CPU numbering assumptions (SMT layout) can differ by architecture/environment.
- **Study notes:** Suggests SMT sibling sharing for this L1I instance.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index1/shared_cpu_map`
- **Purpose:** Bitmask form of CPUs sharing this cache.
- **Important symbol/config:** `0004,00000400` (kernel-formatted cpumap chunks).
- **Dependencies:** Must match `shared_cpu_list` and parser expectations for comma-separated hex groups.
- **Integration role:** Exercises cpumap parsing path used in host capability discovery.
- **Risks:** Endianness/chunk-order parsing bugs are possible if code assumes simpler masks.
- **Study notes:** Keep this pair (`list` + `map`) synchronized when editing fixture data.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index1/size`
- **Purpose:** Declares cache capacity.
- **Important symbol/config:** `32K` (L1 instruction cache size).
- **Dependencies:** Should equal derived geometry from line size/sets/ways.
- **Integration role:** Expected output field in capabilities XML generation tests.
- **Risks:** Unit parsing (`K` vs `KiB`) can cause off-by-1024 issues in consumers.
- **Study notes:** Internally consistent with other geometry files in this index.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index1/type`
- **Purpose:** Indicates cache function class.
- **Important symbol/config:** `Instruction`.
- **Dependencies:** Combined with `level=1` to denote L1I (separate from data/unified caches).
- **Integration role:** Ensures type-specific cache entries are preserved in conversion.
- **Risks:** Code that only expects `Data`/`Unified` may mishandle instruction caches.
- **Study notes:** Important for architectures with split L1 caches.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index1/uevent`
- **Purpose:** Placeholder for sysfs uevent content for this cache node.
- **Important symbol/config:** Empty file.
- **Dependencies:** None apparent in this fixture slice.
- **Integration role:** Represents existence of attribute path even without content.
- **Risks:** Parsers that assume non-empty `uevent` could fail; good negative/empty-case coverage.
- **Study notes:** Empty `uevent` should be treated as valid, not missing data.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-mba_MBps/system/cpu/cpu10/cache/index1/ways_of_associativity`
- **Purpose:** Associativity parameter for cache geometry.
- **Important symbol/config:** `8` ways.
- **Dependencies:** Works with `number_of_sets`, `coherency_line_size`, `size`.
- **Integration role:** Supports accurate cache structure reconstruction in test conversion.
- **Risks:** Some platforms expose non-power-of-two or fully-associative markers; parser robustness matters.
- **Study notes:** Here it is standard set-associative and consistent with declared `32K`.

