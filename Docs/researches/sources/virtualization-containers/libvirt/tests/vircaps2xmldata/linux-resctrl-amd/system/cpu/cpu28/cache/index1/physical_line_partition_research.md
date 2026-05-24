# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index1/physical_line_partition

Source group: `group-030202-a41b5537d27c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index1/coherency_line_size`
- **Purpose:** Encodes cache line size for `cpu28` cache `index1` in the sysfs test fixture.
- **Important value:** `64` bytes.
- **Dependencies:** Interpreted with `number_of_sets`, `ways_of_associativity`, and `size` for cache geometry consistency.
- **Integration role:** Input data for libvirt capability parsing tests (`vircaps2xml`) that model Linux cache topology.
- **Risks:** If line size conflicts with other geometry fields, generated capabilities may be internally inconsistent.
- **Study notes:** `64` is standard for modern x86 L1 caches and matches the provided `32K` size when combined with sets/ways.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index1/id`
- **Purpose:** Provides kernel/sysfs cache identifier for this cache instance.
- **Important value:** `40`.
- **Dependencies:** Consumer logic may use `id` for stable cache object identity across CPUs.
- **Integration role:** Helps libvirt map and deduplicate shared caches during topology construction.
- **Risks:** Treating `id` as globally meaningful across unrelated fixtures can cause brittle assumptions.
- **Study notes:** `id` semantics are kernel-exposed metadata; use as fixture data, not architecture truth.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index1/level`
- **Purpose:** Declares cache hierarchy level.
- **Important value:** `1` (L1).
- **Dependencies:** Must align with `type=Instruction` and L1-typical geometry fields.
- **Integration role:** Drives XML capability output for cache level classification.
- **Risks:** Wrong level would misrepresent topology and invalidate cache-sharing expectations.
- **Study notes:** This fixture describes an L1 instruction cache entry (`index1`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index1/number_of_sets`
- **Purpose:** Defines number of cache sets.
- **Important value:** `64`.
- **Dependencies:** Used with line size and associativity to derive capacity.
- **Integration role:** Part of cache geometry parsed into libvirt capabilities.
- **Risks:** Geometry mismatch vs `size` can reveal fixture drift or parser bugs.
- **Study notes:** `64 sets * 8 ways * 64B` equals `32768B` (32 KiB), matching `size`.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index1/physical_line_partition`
- **Purpose:** Exposes partitioning factor for physical cache lines.
- **Important value:** `1`.
- **Dependencies:** Included in Linux cache capacity formula.
- **Integration role:** Supports accurate size interpretation from raw sysfs geometry.
- **Risks:** Ignoring this field could break correctness on systems where value != 1.
- **Study notes:** Here it is neutral (no extra partition multiplier effect).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index1/shared_cpu_list`
- **Purpose:** Lists logical CPUs sharing this cache.
- **Important value:** `28,60`.
- **Dependencies:** Correlates with `shared_cpu_map`.
- **Integration role:** Critical for modeling cache sharing domains in capabilities XML.
- **Risks:** Incorrect sharing list can distort socket/core/thread topology representation.
- **Study notes:** Two CPUs suggest sibling-thread sharing (SMT pair) for this L1I instance in fixture data.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index1/shared_cpu_map`
- **Purpose:** Bitmask form of shared CPUs.
- **Important value:** `10000000,10000000`.
- **Dependencies:** Alternative representation of `shared_cpu_list`; parser must decode kernel mask format correctly.
- **Integration role:** Verifies mask-based parsing paths, not only list parsing.
- **Risks:** Endianness/chunk-order misinterpretation can map sharing to wrong CPUs.
- **Study notes:** Should be consistent with the listed CPUs (`28,60`) in this fixture.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index1/size`
- **Purpose:** Declares cache capacity string as exposed by sysfs.
- **Important value:** `32K`.
- **Dependencies:** Should match computed size from line size, sets, ways, and partition.
- **Integration role:** Directly consumed for cache-size reporting in generated capabilities.
- **Risks:** Unit parsing (`K` vs KiB expectations) can cause subtle test failures.
- **Study notes:** Consistent with computed 32 KiB from other fields.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index1/type`
- **Purpose:** Specifies cache function type.
- **Important value:** `Instruction`.
- **Dependencies:** Must align with level and sharing characteristics.
- **Integration role:** Distinguishes instruction/data/unified caches in capability XML output.
- **Risks:** Mislabeling impacts scheduler/topology-aware consumers relying on cache type.
- **Study notes:** Combined with `level=1`, this models L1I specifically.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index1/uevent`
- **Purpose:** Placeholder for sysfs uevent metadata.
- **Important value:** empty content.
- **Dependencies:** Typically none for cache topology extraction in this fixture.
- **Integration role:** Preserves realistic sysfs file presence even when unused.
- **Risks:** Parsers assuming non-empty uevent data could fail unexpectedly.
- **Study notes:** Empty file suggests tests focus on cache attribute files, not uevent parsing.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu28/cache/index1/ways_of_associativity`
- **Purpose:** Specifies cache associativity.
- **Important value:** `8`.
- **Dependencies:** Combined with sets and line size for geometry/capacity validation.
- **Integration role:** Helps libvirt represent cache structure accurately in capabilities.
- **Risks:** Wrong associativity can make fixture internally inconsistent with `size`.
- **Study notes:** `8-way` is consistent with common AMD L1I characteristics and the provided `32K` total size.

