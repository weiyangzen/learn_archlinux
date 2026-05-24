# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index2/shared_cpu_list

Source group: `group-030946-c4ed5f31ec02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index2/id`

- **Purpose:** Fixture value for sysfs cache identifier (`id`) for CPU6 cache `index2`.
- **Important symbols/config:** `8` (cache ID).
- **Dependencies:** Interpreted together with sibling cache attributes under the same `index2` directory.
- **Integration role:** Helps libvirt test logic correlate cache entries that may be shared across CPUs by ID.
- **Risks:** If ID is inconsistent with other fixture files, cache-topology parsing tests may validate the wrong grouping.
- **Study notes:** In Linux cache sysfs, `id` is often used to identify a shared cache instance independent of per-CPU path.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index2/level`

- **Purpose:** Declares cache hierarchy level for this cache entry.
- **Important symbols/config:** `2` (L2 cache).
- **Dependencies:** Should align with `type`, `size`, and sharing fields for realistic topology.
- **Integration role:** Feeds capability conversion tests that emit cache level information into XML.
- **Risks:** Wrong level value can misrepresent topology and invalidate higher-level scheduling/resource assumptions in tests.
- **Study notes:** Level is numeric in sysfs; parser correctness depends on exact integer handling.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index2/shared_cpu_list`

- **Purpose:** Human-readable CPU sharing list for this cache.
- **Important symbols/config:** `6` (only CPU6 listed as sharing this cache).
- **Dependencies:** Must be coherent with `shared_cpu_map`.
- **Integration role:** Used by tests that parse CPU affinity/sharing sets from sysfs-like data.
- **Risks:** Divergence from bitmap representation can expose or mask parser bugs depending on which field code prefers.
- **Study notes:** Single-value list indicates no cross-core sharing in this fixture entry.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index2/shared_cpu_map`

- **Purpose:** Hex bitmap form of CPUs sharing this cache.
- **Important symbols/config:** `040` (bitmap with CPU6 bit set).
- **Dependencies:** Semantic equivalent of `shared_cpu_list=6`.
- **Integration role:** Validates bitmap parsing path in libvirt capability/resctrl test coverage.
- **Risks:** Endianness/bit-order interpretation errors are common; malformed width/padding handling can break parsing.
- **Study notes:** Value appears intentionally padded; tests may implicitly check tolerance for leading zeroes.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index2/size`

- **Purpose:** Cache capacity attribute in sysfs text form.
- **Important symbols/config:** `256K`.
- **Dependencies:** Should be interpreted with `level=2` and `type=Unified`.
- **Integration role:** Exercises size-string parsing and unit normalization in capability generation.
- **Risks:** Unit parsing bugs (`K` vs KiB assumptions) can cause incorrect XML numeric output.
- **Study notes:** Keep an eye on whether parser preserves original unit text or converts to bytes internally.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl/system/cpu/cpu6/cache/index2/type`

- **Purpose:** Declares cache type classification.
- **Important symbols/config:** `Unified`.
- **Dependencies:** Combined with `level`/`size` to describe cache characteristics.
- **Integration role:** Contributes to generated capability XML fields describing cache nature (unified vs instruction/data).
- **Risks:** Case-sensitive or enum-mapping errors can break parser behavior in tests.
- **Study notes:** `Unified` implies shared instruction+data cache behavior for this fixture cache node.

