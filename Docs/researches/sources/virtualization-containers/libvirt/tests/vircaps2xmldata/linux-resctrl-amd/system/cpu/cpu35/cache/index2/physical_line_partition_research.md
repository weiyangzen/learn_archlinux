# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index2/physical_line_partition

Source group: `group-030259-979c5e723cd5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index2/coherency_line_size`
- **Purpose:** Fixture value for sysfs cache attribute `coherency_line_size` at `cpu35/cache/index2`.
- **Important value:** `64` (bytes), the cache line size used for coherence granularity.
- **Integration role:** Consumed by libvirt test parsing (`vircaps2xml` path) to model cache geometry in generated capabilities XML.
- **Risks / study notes:** Unit is implied by kernel sysfs convention (bytes). Parsing must treat as integer text without suffix.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index2/id`
- **Purpose:** Fixture cache identifier for this cache index instance.
- **Important value:** `3`.
- **Integration role:** Helps distinguish this cache object from other cache IDs/indices when building topology.
- **Risks / study notes:** `id` is not the same thing as `index2`; code/tests must not conflate these fields.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index2/level`
- **Purpose:** Declares cache hierarchy level.
- **Important value:** `2` (L2 cache).
- **Integration role:** Used to emit correct `<cache level='2'>`-style semantics in capability XML.
- **Risks / study notes:** Must be parsed numerically; incorrect level mapping would misrepresent topology and resctrl-related capability behavior.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index2/number_of_sets`
- **Purpose:** Cache geometry parameter.
- **Important value:** `2048` sets.
- **Integration role:** Combined with line size and associativity to represent cache capacity/details.
- **Risks / study notes:** Cross-check with other files is important; inconsistent geometry would indicate a broken fixture or parser assumptions.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index2/physical_line_partition`
- **Purpose:** Cache partitioning factor in sysfs geometry model.
- **Important value:** `1` (no extra partition multiplier).
- **Integration role:** Part of capacity/shape interpretation for this cache entry.
- **Risks / study notes:** Often overlooked field; parser should still read it to keep kernel-consistent geometry handling.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index2/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing scope for this cache.
- **Important value:** `3,35`.
- **Integration role:** Defines which logical CPUs share this L2 cache in topology modeling.
- **Risks / study notes:** Parser must handle comma-separated CPU lists correctly; this value implies non-singleton shared cache scope.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index2/shared_cpu_map`
- **Purpose:** Bitmask form of cache sharing scope.
- **Important value:** `00000008,00000008`.
- **Integration role:** Alternative to `shared_cpu_list`; may be used by code paths preferring bitmap parsing.
- **Risks / study notes:** Endianness/chunk-order interpretation matters. Should remain consistent with `shared_cpu_list` (`3,35`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index2/size`
- **Purpose:** Reported cache capacity string.
- **Important value:** `1024K`.
- **Integration role:** Directly feeds cache size representation in generated capabilities data.
- **Risks / study notes:** Contains unit suffix; parser must support `K`-style sysfs values. Consistency check: `2048 * 64 * 8 * 1 = 1,048,576 bytes` (=1024 KiB), matching this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index2/type`
- **Purpose:** Cache type classification.
- **Important value:** `Unified`.
- **Integration role:** Indicates this cache serves both instruction and data paths.
- **Risks / study notes:** String matching should be robust to expected kernel spellings (`Data`, `Instruction`, `Unified`).

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index2/uevent`
- **Purpose:** Placeholder for sysfs `uevent` content in fixture tree.
- **Important value:** empty file.
- **Integration role:** Verifies parser/test behavior when optional or irrelevant sysfs file exists but has no payload.
- **Risks / study notes:** Reader logic should tolerate empty content without treating it as parse failure.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu35/cache/index2/ways_of_associativity`
- **Purpose:** Cache associativity parameter.
- **Important value:** `8` ways.
- **Integration role:** Together with sets/line size/partition describes L2 cache structure for capability export.
- **Risks / study notes:** Numeric parsing and geometry consistency checks are important; wrong associativity would distort modeled cache characteristics.

