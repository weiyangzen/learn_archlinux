# Research: sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index1/physical_line_partition

Source group: `group-030160-0c20ee9b6ea2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index1/coherency_line_size`
- **Purpose:** Fixture value for cache line size in bytes (`64`) for `cpu22/cache/index1`.
- **Important symbol/config:** `coherency_line_size=64` (typical L1 line size).
- **Dependencies:** Parsed together with `number_of_sets`, `ways_of_associativity`, and `size` by libvirt test logic consuming sysfs-like cache data.
- **Integration role:** Helps `vircaps2xml` test coverage for cache topology/capacity derivation.
- **Risks:** Unit is implicit (bytes); parser assumptions about numeric format/newlines must match fixture format.
- **Study note:** Cross-check formula: `64 (line) * 64 (sets) * 8 (ways) * 1 (partition) = 32768` bytes (`32K`), consistent with `size`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index1/id`
- **Purpose:** Cache ID fixture (`50`) for this cache index.
- **Important symbol/config:** `id=50` identifies cache instance in kernel sysfs model.
- **Dependencies:** Interpreted with `shared_cpu_list/map` to represent shared cache object across CPUs.
- **Integration role:** Supports stable cache object identity in capability conversion tests.
- **Risks:** ID uniqueness/scope is kernel-defined; tests should avoid over-assuming global semantics.
- **Study note:** Treat as opaque identifier, not an ordered cache level indicator.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index1/level`
- **Purpose:** Cache hierarchy level (`1`).
- **Important symbol/config:** `level=1` indicates L1 cache.
- **Dependencies:** Combined with `type` to distinguish L1I vs L1D in topology output.
- **Integration role:** Drives XML capability fields that encode cache level.
- **Risks:** Mis-parsing as string vs integer can affect sorting/formatting in generated XML.
- **Study note:** Here `level=1` + `type=Instruction` implies L1 instruction cache fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index1/number_of_sets`
- **Purpose:** Fixture for cache set count (`64`).
- **Important symbol/config:** `number_of_sets=64`.
- **Dependencies:** Used with line size/ways/partition for capacity consistency checks.
- **Integration role:** Validates parser handling of granular cache geometry fields.
- **Risks:** If parser trusts this over `size`, inconsistent fixtures could cause derived-size mismatch behavior.
- **Study note:** Value is internally consistent with `size=32K`.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index1/physical_line_partition`
- **Purpose:** Physical line partition count (`1`).
- **Important symbol/config:** `physical_line_partition=1` (no extra partitioning factor).
- **Dependencies:** Part of kernel cache geometry tuple.
- **Integration role:** Ensures complete sysfs field coverage in conversion tests.
- **Risks:** Easy to ignore in implementations; omission could break size derivation on platforms where this is not `1`.
- **Study note:** Here it acts as neutral multiplier in size math.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index1/shared_cpu_list`
- **Purpose:** Human-readable CPU sharing set (`22,54`).
- **Important symbol/config:** Indicates this cache is shared by logical CPUs 22 and 54.
- **Dependencies:** Should align with `shared_cpu_map`.
- **Integration role:** Tests thread/core sharing topology extraction for cache reporting.
- **Risks:** Parser must handle comma-separated lists and possible ranges in other fixtures.
- **Study note:** Pair likely represents SMT siblings sharing L1I on the same core.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index1/shared_cpu_map`
- **Purpose:** Bitmask-form sharing map (`00400000,00400000`).
- **Important symbol/config:** Hex CPU mask split across comma-separated 32-bit chunks.
- **Dependencies:** Should correspond semantically to `shared_cpu_list`.
- **Integration role:** Exercises parser path that consumes kernel cpumap encoding, not just list form.
- **Risks:** Endianness/chunk ordering interpretation bugs are common in cpumap handling.
- **Study note:** Keep validation against `shared_cpu_list` to detect mask parsing regressions.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index1/size`
- **Purpose:** Cache capacity fixture (`32K`).
- **Important symbol/config:** Human-readable size string with `K` suffix.
- **Dependencies:** Must remain consistent with geometry fields.
- **Integration role:** Tests parser normalization of suffixed size strings to internal units/XML output.
- **Risks:** Suffix parsing (`K`, `M`) and decimal-vs-binary assumptions can cause subtle mismatches.
- **Study note:** Geometry-derived 32768 bytes matches `32K` exactly in this fixture.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index1/type`
- **Purpose:** Cache type classification (`Instruction`).
- **Important symbol/config:** `type=Instruction`.
- **Dependencies:** Interpreted with `level` and sharing data to build cache descriptors.
- **Integration role:** Distinguishes instruction cache entries from data/unified cache in capabilities.
- **Risks:** Case-sensitive string matching may break if parser is strict and fixture casing varies.
- **Study note:** Confirms this index represents L1I rather than L1D.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index1/uevent`
- **Purpose:** Placeholder for sysfs `uevent` content; empty in this fixture.
- **Important symbol/config:** Empty file (`""`).
- **Dependencies:** Optional metadata; typically not needed for cache geometry parsing.
- **Integration role:** Verifies test path tolerates missing/empty non-critical sysfs attributes.
- **Risks:** Parsers that treat empty file as error may fail fixture replay.
- **Study note:** Good negative-case coverage for optional sysfs fields.

### FILE: `sources/virtualization-containers/libvirt/tests/vircaps2xmldata/linux-resctrl-amd/system/cpu/cpu22/cache/index1/ways_of_associativity`
- **Purpose:** Associativity fixture (`8` ways).
- **Important symbol/config:** `ways_of_associativity=8`.
- **Dependencies:** Combined with line size/sets/partition for size coherence.
- **Integration role:** Supports accurate cache geometry representation in converted capabilities.
- **Risks:** Some systems expose fully-associative markers differently; parser should handle non-numeric edge cases elsewhere.
- **Study note:** Together with other fields, confirms a standard 32K 8-way L1I profile.

