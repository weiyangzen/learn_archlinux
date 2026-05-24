# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/cache/index0/physical_line_partition

Source group: `group-030243-bea6edcf25ea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/cache/index0/coherency_line_size`
- **Purpose:** Fixture value for Linux sysfs cache attribute `coherency_line_size` for CPU33 L1D cache.
- **Important symbol/config:** `64` (bytes per cache line).
- **Dependencies:** Interpreted with `number_of_sets`, `ways_of_associativity`, and `size` for cache geometry validation.
- **Integration role:** Used by libvirt `vircaps2xml` test data to emulate host cache topology.
- **Risks/study notes:** If changed without matching related files, cache-size consistency checks can fail.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/cache/index0/id`
- **Purpose:** Provides cache instance identifier from sysfs.
- **Important symbol/config:** `1` (cache ID; platform/kernel-defined numbering).
- **Dependencies:** Should align with sibling CPU cache entries sharing the same cache.
- **Integration role:** Helps topology grouping in capability parsing.
- **Risks/study notes:** ID semantics are not globally stable across platforms; tests should treat as fixture-specific.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/cache/index0/level`
- **Purpose:** Indicates cache hierarchy level.
- **Important symbol/config:** `1` (L1 cache).
- **Dependencies:** Must be coherent with `type=Data` and `size=32K` typical L1D profile.
- **Integration role:** Drives XML cache-level emission and hierarchy ordering.
- **Risks/study notes:** Wrong level distorts topology and resctrl-related capability interpretation.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/cache/index0/number_of_sets`
- **Purpose:** Exposes number of cache sets.
- **Important symbol/config:** `64`.
- **Dependencies:** Combined with line size and associativity to derive effective size.
- **Integration role:** Supports deterministic geometry in test expectations.
- **Risks/study notes:** Must remain consistent with `size` (`64 sets * 8 ways * 64B = 32KiB`).

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/cache/index0/physical_line_partition`
- **Purpose:** Sysfs cache partition factor per physical line.
- **Important symbol/config:** `1` (no extra partitioning effect).
- **Dependencies:** Part of size formula in Linux cacheinfo model.
- **Integration role:** Completes cache geometry metadata for parser fidelity.
- **Risks/study notes:** Non-1 values are uncommon; parser handling should still be verified for portability.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/cache/index0/shared_cpu_list`
- **Purpose:** Human-readable CPUs sharing this cache.
- **Important symbol/config:** `1,33`.
- **Dependencies:** Should correspond to `shared_cpu_map`.
- **Integration role:** Encodes cache sharing domain (likely SMT sibling pair in this fixture).
- **Risks/study notes:** Mismatch with bitmap representation can cause topology merge/split bugs.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/cache/index0/shared_cpu_map`
- **Purpose:** Bitmap form of shared CPUs.
- **Important symbol/config:** `00000002,00000002`.
- **Dependencies:** Must map to `shared_cpu_list=1,33` under kernel CPU mask chunking.
- **Integration role:** Tests parser support for map-format sharing masks.
- **Risks/study notes:** Endianness/chunk-order assumptions are common parser pitfalls.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/cache/index0/size`
- **Purpose:** Declared cache capacity.
- **Important symbol/config:** `32K`.
- **Dependencies:** Should equal derived geometry from sets/ways/line/partition.
- **Integration role:** Directly serialized into capabilities XML cache descriptors.
- **Risks/study notes:** Unit parsing (`K` vs `KiB`) must stay consistent in tests and parser logic.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/cache/index0/type`
- **Purpose:** Cache functional type.
- **Important symbol/config:** `Data` (L1D rather than Instruction/Unified).
- **Dependencies:** Interacts with `level` and cache-index ordering.
- **Integration role:** Ensures libvirt emits correct cache type taxonomy.
- **Risks/study notes:** Type normalization/case-sensitivity bugs can break comparisons.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/cache/index0/uevent`
- **Purpose:** Placeholder for sysfs uevent payload.
- **Important symbol/config:** Empty content.
- **Dependencies:** Typically none for static capability extraction.
- **Integration role:** Presence mirrors real sysfs tree shape in fixture.
- **Risks/study notes:** Consumers must tolerate empty optional files without treating as missing-data failure.

### `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu33/cache/index0/ways_of_associativity`
- **Purpose:** Cache associativity metadata.
- **Important symbol/config:** `8` (8-way set associative).
- **Dependencies:** Used with sets and line size to validate total size.
- **Integration role:** Contributes to accurate cache geometry in test-derived capabilities.
- **Risks/study notes:** Any isolated change here can silently desync the fixture unless `size` and related fields are updated together.

